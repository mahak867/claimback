"""Run the fine-tuned ClaimBack adapter locally (e.g. on a free Google Colab GPU) and save its answers.

1. Download the adapter from Adaption (AutoScientist tab, or with the Adaption Python SDK:
   client.autoscientist.download(run_id).write_to_file("adapter.tar.gz")), then:  tar -xzf adapter.tar.gz -d adapter
2. pip install "transformers>=5.13" peft accelerate torch   (Qwen3.5 needs transformers 5.13+)
3. python tools/run_local_adapter.py adapter/ test_clean.jsonl predictions.jsonl
4. python tools/eval_extraction.py test_clean.jsonl predictions.jsonl

The base model is Qwen/Qwen3.5-4B, downloaded from Hugging Face on first run (about 8 GB).
Decoding is greedy. By default the letter is sent alone, as in run 1's training data. For a model trained on the v3 file set
CLAIMBACK_SYSTEM_PROMPT=user, so the prompt matches its training. Use "none" in place of the adapter folder to run the
untuned model. Delete the answers file before a fresh run, because an existing one is continued.
A GPU answers eight letters at a time; CLAIMBACK_BATCH changes that.
"""
import json
import os
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from run_model import IN_KEYS, chat, parse_answer  # noqa: E402

BASE = os.environ.get("CLAIMBACK_BASE", "Qwen/Qwen3.5-4B")


def find_adapter(path: Path) -> Path:
    """The tarball may nest the adapter one level down; find the folder holding adapter_config.json."""
    hits = list(path.rglob("adapter_config.json"))
    if not hits:
        sys.exit(f"No adapter_config.json under {path}")
    return hits[0].parent


def text_only_adapter(adapter: Path) -> Path:
    """Adaption trains on Qwen3.5's multimodal class, whose language layers are named
    `model.language_model.layers.*`. The text-only class names them `model.layers.*`, and PEFT would
    then silently leave the LoRA weights empty. Write a copy with the names mapped."""
    from safetensors.torch import load_file, save_file

    weights = load_file(str(adapter / "adapter_model.safetensors"))
    if not any(".language_model." in k for k in weights):
        return adapter
    out = adapter.parent / (adapter.name + "_text")
    out.mkdir(exist_ok=True)
    for f in adapter.iterdir():
        if f.name != "adapter_model.safetensors" and f.is_file():
            (out / f.name).write_bytes(f.read_bytes())
    save_file({k.replace(".language_model.", "."): v for k, v in weights.items()}, str(out / "adapter_model.safetensors"))
    return out


def main(adapter_dir, test_path, out_path):
    import torch
    from transformers import AutoModelForCausalLM, AutoTokenizer

    # "none" runs the untuned base model, for a like-for-like comparison. CLAIMBACK_NO_ADAPTER=1 does too, but keeps the
    # tokenizer saved with the adapter.
    adapter = None if adapter_dir == "none" else find_adapter(Path(adapter_dir))
    # Use the tokenizer and chat template saved with the adapter: exactly what training used.
    tok = AutoTokenizer.from_pretrained(str(adapter) if adapter and (adapter / "tokenizer_config.json").exists() else BASE)
    # bfloat16 is the training precision and halves memory (~9 GB), so it also fits CPU-only machines.
    model = AutoModelForCausalLM.from_pretrained(
        BASE, dtype=torch.bfloat16, low_cpu_mem_usage=True,
        device_map="auto" if torch.cuda.is_available() else None)
    if adapter and os.environ.get("CLAIMBACK_NO_ADAPTER") != "1":
        from peft import PeftModel
        model = PeftModel.from_pretrained(model, str(text_only_adapter(adapter)))
    model = model.eval()

    rows = [json.loads(l) for l in open(test_path, encoding="utf-8")]
    limit = int(os.environ.get("CLAIMBACK_LIMIT", "0"))
    rows = rows[:limit] if limit else rows
    # A free notebook can disconnect: run the same command again and it carries on after the last saved answer.
    done = len(Path(out_path).read_text(encoding="utf-8").splitlines()) if Path(out_path).exists() else 0
    # The model's own config stops only at <|endoftext|>, but a chat answer ends with <|im_end|>. Without both, every
    # letter runs on to the token limit.
    ends = {tok.eos_token_id, tok.convert_tokens_to_ids("<|im_end|>"), tok.convert_tokens_to_ids("<|endoftext|>")}
    stop = sorted(e for e in ends if isinstance(e, int) and e >= 0)
    # Letters answered at once. 8 should fit a free T4's 15 GB (an estimate); set CLAIMBACK_BATCH=1 if memory runs out.
    batch = max(1, int(os.environ.get("CLAIMBACK_BATCH") or (8 if torch.cuda.is_available() else 1)))
    tok.padding_side = "left"
    if tok.pad_token_id is None:
        tok.pad_token = tok.eos_token
    start = time.time()
    with open(out_path, "a", encoding="utf-8") as f:
        for at in range(done, len(rows), batch):
            prompts = []
            for r in rows[at:at + batch]:
                msgs = chat(next(r[k] for k in IN_KEYS if k in r))  # CLAIMBACK_SYSTEM_PROMPT picks the format, see run_model.chat
                try:  # Qwen chat templates can add a "thinking" block; turn it off where supported.
                    prompts.append(tok.apply_chat_template(msgs, tokenize=False, add_generation_prompt=True, enable_thinking=False))
                except TypeError:
                    prompts.append(tok.apply_chat_template(msgs, tokenize=False, add_generation_prompt=True))
            ids = tok(prompts, return_tensors="pt", padding=True).to(model.device)
            with torch.no_grad():
                out = model.generate(**ids, max_new_tokens=900, do_sample=False, eos_token_id=stop, pad_token_id=tok.pad_token_id)
            for answer in out[:, ids["input_ids"].shape[1]:]:
                f.write(json.dumps(parse_answer(tok.decode(answer, skip_special_tokens=True)), ensure_ascii=False) + "\n")
            f.flush()
            now = at + len(prompts)
            print(f"{now}/{len(rows)}  {(time.time() - start) / (now - done):.1f}s per letter", flush=True)
    print(f"\nWrote {out_path}")


if __name__ == "__main__":
    if len(sys.argv) != 4:
        sys.exit(__doc__)
    main(*sys.argv[1:])
