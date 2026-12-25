"""Write dataset v3: synthetic Indian health-claim rejection letters with their facts as JSON.

Usage:  python tools/dataset_v3/make.py [out_dir]        (default: data/v3)

Writes train.jsonl (1,500), dev.jsonl (100) and test_hard.jsonl (300), the sheet of Tamil and Hindi lines for a fluent
reader, and train_upload.jsonl: the training rows as {"prompt", "completion"}, where the prompt is the instruction plus
the letter. Ask the trained model the same way (CLAIMBACK_SYSTEM_PROMPT=user in tools/run_model.py).
Same seed, same files. Every row is checked before it is written; a bad row stops the run.
"""
import csv
import json
import random
import re
import sys
from datetime import date, timedelta
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from dataset_v3 import bank as B, scaffold as S  # noqa: E402
from run_model import instructed  # noqa: E402
from validate_dataset import check  # noqa: E402

FIELDS = ["insurer_name", "policy_number", "policy_inception_date", "claim_type", "claim_amount_inr",
          "admission_date", "discharge_date", "diagnosis", "rejection_ground", "clause_cited",
          "rejection_reason_quote"]
GROUNDS = sorted(B.BANK)
SEED = 20261225
# (language, how it is used): "para" adds a regional summary under an English letter, "reason" puts only the
# deciding sentence in the regional language, "full" writes the whole letter in it.
LANGUAGE_MIX = [("en", "full")] * 12 + [("ta", "para"), ("ta", "reason"), ("ta", "full"), ("ta", "full")] \
    + [("hi", "para"), ("hi", "reason"), ("hi", "full"), ("hi", "full")]
# Decoy sentences that would contradict the real reason, beyond the reason's own ground.
CLASH = {"non_disclosure_proposal": {"pre_existing_disease"}, "pre_existing_disease": {"non_disclosure_proposal", "waiting_period"},
         "fraud_misrepresentation": {"hospitalisation_not_justified"}, "waiting_period": {"pre_existing_disease"}}
LAYOUTS = {"train": ["letter", "letter", "email", "portal", "sms", "scan", "desk"],
           "test": ["order", "order", "annexure", "chat", "forward", "scan", "order"]}


def rupees(n, rng):
    s = str(n)
    if len(s) > 3:
        head, tail = s[:-3], s[-3:]
        head = re.sub(r"(?<=\d)(?=(\d\d)+$)", ",", head)
        s = head + "," + tail
    forms = [f"Rs. {s}", f"Rs.{s}/-", f"₹{s}", f"INR {n}"]
    if n >= 100000 and n % 1000 == 0:
        forms.append(f"₹{n / 100000:g} lakh")
    return rng.choice(forms)


def show(d, style):
    suffix = "th" if 10 <= d.day % 100 <= 20 else {1: "st", 2: "nd", 3: "rd"}.get(d.day % 10, "th")
    return {"slash": d.strftime("%d/%m/%Y"), "dash": d.strftime("%d-%b-%Y"), "dot": d.strftime("%d.%m.%Y"),
            "long": f"{d.day}{suffix} {d.strftime('%B %Y')}", "iso": d.isoformat()}[style]


def add_months(d, n):
    y, m = divmod(d.month - 1 + n, 12)
    return date(d.year + y, m + 1, min(d.day, 28))


def case(ground, split, lang, mode, rng, sentence=None):
    """Invent one consistent set of facts and the sentence that decides it."""
    c = {"ground": ground, "split": split, "lang": lang, "mode": mode}
    pick = lambda table: rng.choice(table[split])  # noqa: E731
    c["style"] = rng.choice(["slash", "dash", "dot", "long", "iso"])
    adm = date(2025, 1, 5) + timedelta(days=rng.randrange(690))
    wait = rng.choice([24, 36, 48])
    tx = ""
    if ground == "waiting_period":
        dx, wait = pick(B.WAIT_DX)
    elif ground == "treatment_not_covered":
        dx, tx = pick(B.TREATMENTS)
    elif ground == "hospitalisation_not_justified":
        dx = pick(B.MILD_DX)
    elif ground == "excluded_by_clause":
        dx = pick(B.INJURY_DX)
    else:
        dx = pick(B.GENERAL_DX)
    gone = rng.randrange(3, 22) if ground in ("waiting_period", "pre_existing_disease") else rng.randrange(13, 95)
    start = add_months(adm, -gone) - timedelta(days=rng.randrange(1, 9))
    amount = rng.choice([rng.randrange(9, 80) * 1000, rng.randrange(80, 900) * 1000, rng.randrange(9000, 600000)])
    lapse = adm - timedelta(days=rng.randrange(4, 75))
    cap = max(5000, int(amount * rng.uniform(.3, .8)) // 1000 * 1000)
    doc, doc2 = rng.sample(B.DOCS[split], 2)
    c.update(dx=dx, adm=adm, dis=adm + timedelta(days=rng.randrange(1, 12)), start=start, amount=amount,
             insurer=pick(B.INSURERS), tpa=pick(B.TPAS), hosp=pick(B.HOSPITALS), city=pick(B.CITIES),
             person=pick(B.PEOPLE), sent=adm + timedelta(days=rng.randrange(14, 70)))
    letters = "".join(w[0] for w in c["insurer"].split()[:3]).upper()
    c["policy"] = rng.choice([f"{letters}/{rng.randrange(10**5, 10**6)}/{adm.year - 1}", f"{letters}-{rng.randrange(10**7, 10**8)}",
                              f"{rng.randrange(10**11, 10**12)}", f"P{rng.randrange(10**8, 10**9)}"])
    c["claim"] = rng.choice([f"CLM{rng.randrange(10**6, 10**7)}", f"{letters}-C-{rng.randrange(10**5, 10**6)}", f"{adm.year}{rng.randrange(10**6, 10**7)}"])
    reason_lang = lang if mode in ("reason", "full") else "en"
    entry = sentence or rng.choice(B.BANK[ground][split][reason_lang])
    text = entry if isinstance(entry, str) else entry[0]
    c["bank_line"] = text
    reason = text.format(dx=dx, past=pick(B.PAST), yrs=rng.randrange(3, 13), wait=wait, gone=gone, doc=doc, doc2=doc2,
                         tx=tx, cap=rupees(cap, rng), adm=show(adm, c["style"]), lapse=show(lapse, c["style"]), hosp=c["hosp"])
    c["reason"] = reason[0].upper() + reason[1:]
    c["paid"] = cap if ground == "amount_limited" else None
    c["type"] = "partial_settlement" if ground == "amount_limited" else rng.choice(["cashless", "reimbursement"])
    # Facts the letter leaves out; the answer is then null.
    c["hide"] = {f for f, p in (("policy", .25), ("start", .5), ("type", .4), ("dis", .15), ("dx", .08), ("amount", .08)) if rng.random() < p}
    if ground == "amount_limited":
        c["hide"].discard("type")  # part payment is always stated, since the wording gives it away
    if c["type"] == "cashless":
        c["hide"].add("dis") if rng.random() < .5 else None
    if "after the patient" in text or "பிறகே காப்பீடு வாங்கப்பட்டது" in text or "बाद बीमा खरीदा" in text:
        c["hide"].add("start")  # cover bought after admission: no start date is given
    # Clause: number with its wording, number alone, or none.
    roll = rng.random()
    if roll < .15:
        c["clause"] = None
    else:
        num = rng.choice({"train": ["Clause {a}.{b}", "Section {a}({r})", "Condition No. {a}{b}", "Exclusion {a}.{b}({r})"],
                          "test": ["Para {a}.{b} of Part D", "Article {a}{b}", "Sub-clause {a}({r})({b})"]}[split])
        num = num.format(a=rng.randrange(2, 9), b=rng.randrange(1, 9), r=rng.choice(["i", "ii", "iii", "iv"]))
        q = rng.choice(["'", '"'])
        c["clause"] = num if roll < .35 else f"{num}: {q}{pick(B.CLAUSES[ground])}{q}"
    return c


def facts(c, rng, sep, only=None):
    """The labelled facts, in random order, with claim numbers always present as a decoy for the policy number."""
    lang = c["lang"] if c["mode"] == "full" else "en"
    lab, types = S.LABELS[lang][c["split"]], S.TYPE_WORDS[lang][c["split"]]
    vals = {"policy": c["policy"], "claim": c["claim"], "amount": rupees(c["amount"], rng), "adm": show(c["adm"], c["style"]),
            "dis": show(c["dis"], c["style"]), "dx": c["dx"], "start": show(c["start"], c["style"]),
            "type": rng.choice(types[c["type"]]), "patient": c["person"], "hosp": f"{c['hosp']}, {c['city']}"}
    keys = [k for k in vals if k not in c["hide"] and (only is None or k in only)]
    rng.shuffle(keys)
    c["shown"] = set(keys)
    return [f"{rng.choice(lab[k])}{sep}{vals[k]}" for k in keys]


def prose(c, rng):
    """The same facts inside sentences, English only."""
    a, st = rupees(c["amount"], rng), c["style"]
    train = c["split"] == "train"
    shown = {k for k in ("policy", "claim", "amount", "adm", "dis", "dx", "start", "type") if k not in c["hide"]}
    c["shown"] = shown
    kind = rng.choice(S.TYPE_WORDS["en"][c["split"]][c["type"]])
    out, renewed = [], c["ground"] not in ("policy_not_in_force", "waiting_period")
    dates = f"from {show(c['adm'], st)} to {show(c['dis'], st)}" if "dis" in shown else f"on {show(c['adm'], st)}"
    ill = f" with {c['dx']}" if "dx" in shown else ""
    amt = f" for {a}" if "amount" in shown else ""
    if train:
        out.append(f"Your claim no. {c['claim']}{amt} relates to {c['person']}, who was admitted to {c['hosp']}, {c['city']} {dates}{ill}.")
        if "type" in shown:
            out.append(f"It was registered as: {kind}.")
        if "policy" in shown:
            out.append(f"The cover is under policy {c['policy']}.")
        if "start" in shown:
            out.append(f"You have been insured with us since {show(c['start'], st)}" + (f", and the last renewal was on {show(add_months(c['sent'], -5), st)}." if renewed else "."))
    else:
        if "policy" in shown:
            out.append(f"This concerns the contract numbered {c['policy']}.")
        if "start" in shown:
            out.append(f"Risk was first assumed on {show(c['start'], st)}" + (f"; the current year's schedule is dated {show(add_months(c['sent'], -4), st)}." if renewed else "."))
        out.append(f"{c['person']} was an inmate of {c['hosp']}, {c['city']} {dates}{ill}, and the matter bears our file number {c['claim']}.")
        if "amount" in shown:
            out.append(f"A sum of {a} was sought, against a sum insured of {rupees(rng.choice([3, 5, 10]) * 100000, rng)}.")
        if "type" in shown:
            out.append(f"The request was for: {kind}.")
    return out


def body(c, rng, long=False):
    """Decision paragraphs. Exactly one sentence is the deciding reason."""
    split, regional = c["split"], c["mode"] == "full" and c["lang"] != "en"
    clash = CLASH.get(c["ground"], set()) | {c["ground"]}
    if regional:
        R = S.REGIONAL[c["lang"]][split]
        decoys = [d[1] for d in R["decoy"] if d[0] not in clash]
        verdict = rng.choice(R["partial" if c["paid"] else "verdict"])[0]
        filler, closing, lead = [rng.choice(R["intro"])[0]], rng.choice(R["closing"])[0], None
    else:
        decoys = [d[1] for d in B.DECOYS[split] if d[0] not in clash]
        verdict = rng.choice((S.VERDICT_PARTIAL if c["paid"] else S.VERDICT)[split])
        filler, closing = rng.sample(S.FILLER[split], 3 if long else 1), rng.choice(S.CLOSING[split])
        lead = rng.choice(S.CLAUSE_LEAD[split])
    k = rng.choice([1, 2, 3]) if long else rng.choice([0, 1, 1, 2])
    pre = filler + rng.sample(decoys, min(k, len(decoys)))
    rng.shuffle(pre)
    core = [c["reason"]]
    if c["clause"]:
        core.insert(rng.choice([0, 1]), lead.format(c=c["clause"]) if lead else c["clause"] + ".")
    if c["paid"] and not regional and "type" in c["shown"]:
        core.insert(0, f"A payment of {rupees(c['paid'], rng)} has been released.")
    return pre, core, verdict, closing


def scan(text, spans, facts_kept, rng):
    """Scanner noise: wrapped lines, stray marks, lost spaces, look-alike letters. Never on digits; a look-alike
    letter inside the deciding sentence is also put in the answer, because answers copy the letter as printed."""
    if rng.random() < .35 and re.search(r"[a-z]", spans["reason"]) and re.match(r"[ -~]+$", spans["reason"]):
        words = spans["reason"].split(" ")
        idx = [i for i, w in enumerate(words) if re.fullmatch(r"[a-z]{5,}", w) and re.search("[lm]", w)]
        if idx:
            i = rng.choice(idx)
            words[i] = words[i].replace("m", "rn", 1) if "m" in words[i] else words[i].replace("l", "1", 1)
            new = " ".join(words)
            text, spans["reason"] = text.replace(spans["reason"], new), new
    lines = []
    for para in text.split("\n"):
        line = ""
        for w in para.split(" "):
            if len(line) + len(w) > 62:
                lines.append(line)
                line = w
            else:
                line = f"{line} {w}" if line else w
        lines.append(line)
    keep = [re.sub(r"\s+", " ", v) for v in [*spans.values(), *facts_kept] if v]
    keep = [k for k in keep if k in re.sub(r"\s+", " ", text)]
    for i, ln in enumerate(lines):
        r = rng.random()
        if not ln.strip():
            lines[i] = rng.choice([". .", "| |", "~ -", "' ."]) if r < .3 else ln
        elif r < .2 and not re.search(r"\d", ln):  # lose one space, unless that damages a quoted answer
            lines[i] = re.sub(r"([a-z]) ([a-z])", r"\1\2", ln, count=1)
            if any(k not in re.sub(r"\s+", " ", "\n".join(lines)) for k in keep):
                lines[i] = ln
    return "\n".join(lines)


def write_letter(c, rng):
    split, lang, mode, regional = c["split"], c["lang"], c["mode"], c["mode"] == "full" and c["lang"] != "en"
    layout = rng.choice(LAYOUTS[split])
    if regional and layout in ("letter", "order", "desk", "forward"):
        layout = "regional"
    c["layout"] = layout
    ins, tpa, st = c["insurer"], c["tpa"], c["style"]
    via = rng.random() < .4 and layout not in ("sms", "chat")
    if layout == "regional":
        R = S.REGIONAL[lang][split]
        f = facts(c, rng, ": ")
        pre, core, verdict, closing = body(c, rng)
        text = "\n".join([ins, show(c["sent"], st), "", rng.choice(R["greet"])[0], ""] + f + ["", " ".join(pre), " ".join(core), verdict, "", closing, "", ins])
    elif layout == "letter":
        fs = prose(c, rng) if rng.random() < .5 else None
        table = facts(c, rng, rng.choice([": ", " : ", " - "])) if fs is None else []
        pre, core, verdict, closing = body(c, rng, long=rng.random() < .5)
        head = [ins.upper() if rng.random() < .2 else ins, f"Claims Department, {c['city']}", f"Date: {show(c['sent'], st)}", "", f"To: {c['person']}", ""]
        c["insurer_shown"] = head[0]
        text = "\n".join(head + table + (["", ] if table else []) + ["Dear Sir/Madam,", "", rng.choice(S.INTRO[split]) + (" " + " ".join(fs) if fs else ""), " ".join(pre), "", " ".join(core), verdict, "", closing, "", "Yours faithfully,", f"For {tpa} on behalf of {ins}" if via else f"For {ins}"])
    elif layout == "email":
        fs = prose(c, rng) if not regional else facts(c, rng, ": ")
        pre, core, verdict, closing = body(c, rng)
        text = "\n".join([f"Subject: Update on your claim {c['claim']}", f"From: claims desk, {ins}", ""] + (["Hello " + c["person"] + ",", ""] if not regional else []) + [" ".join(fs) if not regional else "\n".join(fs), "", " ".join(pre), " ".join(core) + " " + verdict, "", closing, "", ins + (f" (serviced by {tpa})" if via else "")])
    elif layout == "portal":
        f = facts(c, rng, rng.choice([" | ", ": ", " = "]))
        _, core, verdict, _ = body(c, rng)
        text = "\n".join([f"{tpa} | Claim status", f"Insurer: {ins}"] + f + ["Status: " + ("SETTLED IN PART" if c["paid"] and "type" in c["shown"] else "CLOSED"), "Remarks: " + " ".join(core), f"Updated: {show(c['sent'], st)}"])
    elif layout == "sms":
        c["hide"] |= {"start"}
        f = facts(c, rng, " ", only={"policy", "claim", "amount", "adm", "dx", "type"})
        if c["clause"] and ":" in c["clause"]:
            c["clause"] = c["clause"].split(":")[0]
        text = f"{ins}: " + ", ".join(f) + ". " + c["reason"] + (f" Ref {c['clause']}." if c["clause"] else "")
    elif layout == "desk":
        fs = prose(c, rng)
        pre, core, verdict, _ = body(c, rng)
        text = "\n".join([f"{c['hosp']}, insurance desk", "", f"Dear {c['person']},", f"{ins} has sent us the reply below about you. " + " ".join(fs), "", "Reply received:", " ".join(core), verdict, "", " ".join(pre), "", "Please settle the bill at the cash counter or speak to the insurer."])
    elif layout == "order":
        fs = prose(c, rng)
        pre, core, verdict, closing = body(c, rng, long=True)
        paras = fs + pre
        paras.insert(rng.randrange(len(fs), len(paras) + 1), " ".join(core))
        paras += [verdict, closing]
        text = "\n".join([ins, f"Office of the Divisional Manager, {c['city']}", f"Dated {show(c['sent'], st)}", "", f"Addressed to: {c['person']}", "", rng.choice(S.INTRO[split]), ""] + [f"{i}. {p}" for i, p in enumerate(paras, 1)] + ["", (f"{tpa}, for and on behalf of {ins}" if via else f"Authorised signatory, {ins}")])
    elif layout == "annexure":
        f = facts(c, rng, rng.choice([" :: ", " -> ", "\t"]))
        pre, core, verdict, _ = body(c, rng)
        text = "\n".join([f"ANNEXURE A: {ins}", "-" * 30] + f + ["-" * 30, "OBSERVATIONS", *[f"* {p}" for p in pre], f"* {' '.join(core)}", "OUTCOME", verdict])
    elif layout == "chat":
        f = facts(c, rng, " ", only={"policy", "claim", "amount", "adm", "dx", "type", "dis"})
        if c["clause"] and ":" in c["clause"]:
            c["clause"] = c["clause"].split(":")[0]
        text = "\n".join([f"[{ins} support chat]", f"You: any news on {c['claim']}?", "Agent: checking, please wait", "Agent: " + "; ".join(f), "Agent: " + c["reason"], "You: what does that mean", "Agent: " + (f"see {c['clause']} in your booklet" if c["clause"] else "it means we cannot take it further"), "You: ok"])
        c["shown"].add("claim")
    elif layout == "forward":
        fs = prose(c, rng)
        pre, core, verdict, closing = body(c, rng)
        text = "\n".join(["---------- Forwarded message ----------", f"From: {tpa}", f"Sent: {show(c['sent'], st)}", "", "FYI, see what came today. Can we do anything about it?", "", f"> Principal: {ins}", "> " + " ".join(fs), "> " + " ".join(pre), "> " + " ".join(core), "> " + verdict + " " + closing])
    else:  # scan
        f = facts(c, rng, ": ") if regional or rng.random() < .5 else prose(c, rng)
        pre, core, verdict, closing = body(c, rng, long=not regional)
        text = "\n".join([ins, show(c["sent"], st), ""] + f + ["", " ".join(pre), "", " ".join(core), verdict, "", closing, ins])
    if mode == "para":
        text += "\n\n" + rng.choice(S.REGIONAL[lang][split]["summary"])[0]
    spans = {"reason": c["reason"], "clause": c["clause"]}
    if layout == "scan":
        text = scan(text, spans, [c["dx"], ins, c["type"]], rng)
    sh = c["shown"]
    if c["dx"].lower() in re.sub(r"\s+", " ", text).lower():
        sh.add("dx")  # named in the deciding sentence even if not in the details
    gold = {"insurer_name": c.get("insurer_shown", ins),
            "policy_number": c["policy"] if "policy" in sh else None,
            "policy_inception_date": c["start"].isoformat() if "start" in sh else None,
            "claim_type": c["type"] if "type" in sh else None,
            "claim_amount_inr": c["amount"] if "amount" in sh else None,
            "admission_date": c["adm"].isoformat() if "adm" in sh else None,
            "discharge_date": c["dis"].isoformat() if "dis" in sh else None,
            "diagnosis": c["dx"] if "dx" in sh else None,
            "rejection_ground": c["ground"], "clause_cited": spans["clause"], "rejection_reason_quote": spans["reason"]}
    return text, gold


def strict_check(text, gold):
    """Checks beyond validate_dataset.check: exact copies, no answer given away, nothing labelled that is not printed."""
    bad = list(check({"prompt": text, "completion": gold})[0])
    flat = re.sub(r"\s+", " ", text)
    for k in ("clause_cited", "rejection_reason_quote", "policy_number"):
        if gold[k] and gold[k] not in flat:
            bad.append(f"{k} is not an exact copy")
    for k in ("insurer_name", "diagnosis"):
        if gold[k] and gold[k].lower() not in flat.lower():
            bad.append(f"{k} is not printed")
    if flat.count(gold["rejection_reason_quote"]) != 1:
        bad.append("deciding sentence is not printed exactly once")
    if any(g in text for g in B.BANK):
        bad.append("ground label printed in the letter")
    if list(gold) != FIELDS:
        bad.append("keys missing or out of order")
    if re.search(r"\{\w+\}", text):
        bad.append("unfilled slot")
    return bad


def build(split, n, rng, seen):
    rows, per = [], n // len(GROUNDS)
    order = []
    for i in range(per):
        for g in GROUNDS:
            order.append((g, i))
    decks = {}
    for g, i in order:  # row blocks of ten hold one letter per ground, so any prefix is balanced
        lang, mode = LANGUAGE_MIX[(i * 7 + GROUNDS.index(g) * 3) % len(LANGUAGE_MIX)]
        key = (g, lang if mode != "para" else "en")
        if not decks.get(key):  # deal every sentence before repeating one
            decks[key] = rng.sample(B.BANK[g][split][key[1]], len(B.BANK[g][split][key[1]]))
        sentence = decks[key].pop()
        for _ in range(50):
            c = case(g, split, lang, mode, rng, sentence)
            text, gold = write_letter(c, rng)
            if text not in seen:
                break
        problems = strict_check(text, gold)
        if problems:
            raise SystemExit(f"bad {split} row ({c['layout']}, {lang}/{mode}): {problems}\n{text}\n{gold}")
        seen.add(text)
        rows.append({"prompt": text, "completion": json.dumps(gold, ensure_ascii=False),
                     "meta": {"synthetic": True, "version": "v3", "split": split, "language": lang, "language_use": mode if lang != "en" else "none",
                              "layout": c["layout"], "sentence": c["bank_line"]}})
    return rows


def review_rows():
    for g in GROUNDS:
        for split in ("train", "test"):
            for lang in ("ta", "hi"):
                for text, english in B.BANK[g][split][lang]:
                    yield lang, split, f"reason: {g}", text, english
    for lang, by in S.REGIONAL.items():
        for split, parts in by.items():
            for part, items in parts.items():
                for it in items:
                    yield lang, split, part, it[-2], it[-1]
        for k, v in S.LABELS[lang]["train"].items():
            yield lang, "both", "label", v[0], S.LABEL_MEANING[k]
        for k, v in S.TYPE_WORDS[lang]["train"].items():
            yield lang, "both", "claim type", v[0], k


def main(out_dir="data/v3"):
    out = Path(out_dir)
    out.mkdir(parents=True, exist_ok=True)
    seen, rng = set(), random.Random(SEED)
    train = build("train", 1600, rng, seen)
    dev, train = train[-100:], train[:-100]
    test = build("test", 300, rng, seen)
    for name, rows in (("train", train), ("dev", dev), ("test_hard", test)):
        with open(out / f"{name}.jsonl", "w", encoding="utf-8") as f:
            for r in rows:
                f.write(json.dumps(r, ensure_ascii=False) + "\n")
        print(f"{name}: {len(rows)} rows")
    with open(out / "train_upload.jsonl", "w", encoding="utf-8") as f:
        for r in train:
            f.write(json.dumps({"prompt": instructed(r["prompt"]), "completion": r["completion"]}, ensure_ascii=False) + "\n")
    with open(out / "language-review.csv", "w", newline="", encoding="utf-8-sig") as f:
        w = csv.writer(f)
        w.writerow(["language", "used in", "part", "text", "meant to say", "reads correctly? (yes/no)", "corrected text"])
        for row in review_rows():
            w.writerow([*row, "", ""])


if __name__ == "__main__":
    main(*sys.argv[1:])
