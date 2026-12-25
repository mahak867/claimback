# Serving the open model for free

Checked 24 and 25 December 2026. Limits change, so read them again before the finals. Nothing here has been set up or timed with ClaimBack.

| Option | What it needs | Limits | Verdict |
| --- | --- | --- | --- |
| **Hugging Face ZeroGPU Space** | A verified account older than 30 days; a Gradio app; the adapter uploaded | GPU time per caller per day: 2 minutes signed out, 5 minutes on a free account. 60 seconds per call by default | **First choice** |
| **Laptop, 4-bit GGUF with llama.cpp or Ollama** | About 2.7 GB of disk and 3.5 GB of memory; the adapter merged and converted | A published test got about 8 tokens a second on a 16-core server processor. Ours will differ | **Backup, and proof it runs locally** |
| OpenRouter free models | An API key | 20 requests a minute, 50 a day. Which free models exist changes | Untuned only, sample letters only |
| Google Colab, free | A notebook | Rules out serving a web app; GPU not guaranteed | Testing only |
| Kaggle | A notebook | About 30 GPU hours a week; stops after 60 idle minutes | Testing, or a free training run |
| Hugging Face Inference Providers | | No monthly free credit for free accounts | No |

## Things to know

- **The daily limit on ZeroGPU belongs to whoever is calling.** If our site's server calls the Space with our token, every visitor shares our 5 minutes. If judges open the Space signed out, each gets 2 minutes.
- An answer is roughly 200 to 300 tokens. That should take seconds on a GPU and around half a minute or more on a laptop. This is an estimate: time it first.
- A free Space can take a while to wake. Open it before the demo.
- Letters hold health details. Don't send real ones to a third-party service. Use the sample letters in the demo.
- A file removed from a public Hugging Face repo stays in its history. The adapter was trained on synthetic letters only, so it holds no one's details, but publishing it is still a choice to make on purpose.

## Order of fallbacks in the demo

1. The live Space.
2. The model on the laptop.
3. Saved real answers for the three sample letters, labelled "saved result".
4. The rules engine, which runs in the browser and always works.
5. A recorded video of the whole flow.

Never show a saved answer as if it were live.
