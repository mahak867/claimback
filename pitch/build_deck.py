"""Build the ClaimBack pitch deck as an editable PowerPoint file.

Usage:
    python pitch/build_deck.py                       # writes pitch/ClaimBack_pitch_deck.pptx
    soffice --headless --convert-to pdf --outdir pitch pitch/ClaimBack_pitch_deck.pptx

Needs python-pptx. The deck uses the Inter font; PowerPoint or Google Slides
substitute a similar sans-serif if it is not installed.
"""
from pathlib import Path

from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
from pptx.util import Emu, Inches, Pt

HERE = Path(__file__).resolve().parent
OUT = HERE / "ClaimBack_pitch_deck.pptx"
IMG = HERE / "images"

FONT = "Inter"
CREAM = RGBColor(0xF8, 0xF8, 0xF3)
GREY = RGBColor(0xEF, 0xEF, 0xEC)
GREEN = RGBColor(0x0E, 0x6B, 0x55)
INK = RGBColor(0x1A, 0x1A, 0x1A)
MUTED = RGBColor(0x55, 0x55, 0x55)
LINE = RGBColor(0xDD, 0xDD, 0xD6)
WHITE = RGBColor(0xFF, 0xFF, 0xFF)
YELLOW = RGBColor(0xF7, 0xE0, 0x6B)

W, H = Inches(13.333), Inches(7.5)
M = Inches(0.6)  # side margin

prs = Presentation()
prs.slide_width, prs.slide_height = W, H
BLANK = prs.slide_layouts[6]


def slide(bg=CREAM):
    s = prs.slides.add_slide(BLANK)
    s.background.fill.solid()
    s.background.fill.fore_color.rgb = bg
    return s


def text(s, x, y, w, h, runs, size=14, color=INK, bold=False, align=PP_ALIGN.LEFT,
         anchor=MSO_ANCHOR.TOP, spacing=1.1):
    """runs: a string, or a list of paragraphs; each paragraph a string or list of (text, bold) pairs."""
    box = s.shapes.add_textbox(x, y, w, h)
    tf = box.text_frame
    tf.word_wrap = True
    tf.vertical_anchor = anchor
    tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = 0
    paras = [runs] if isinstance(runs, str) else runs
    for i, para in enumerate(paras):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.alignment = align
        p.line_spacing = spacing
        parts = [(para, bold)] if isinstance(para, str) else para
        for t, b in parts:
            r = p.add_run()
            r.text = t
            r.font.name = FONT
            r.font.size = Pt(size)
            r.font.bold = b
            r.font.color.rgb = color
    return box


def eyebrow(s, label, color=GREEN):
    text(s, M, Inches(0.55), Inches(8), Inches(0.3), label, size=12, color=color, bold=True)


def title(s, t, color=INK, y=Inches(0.95), size=32):
    text(s, M, y, W - 2 * M, Inches(1.2), t, size=size, color=color, bold=True, spacing=1.0)


def card(s, x, y, w, h, fill=WHITE, border=LINE):
    r = s.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, x, y, w, h)
    r.adjustments[0] = 0.04
    r.fill.solid()
    r.fill.fore_color.rgb = fill
    r.line.color.rgb = border
    r.line.width = Pt(0.75)
    r.shadow.inherit = False
    return r


def footer(s, t):
    text(s, M, H - Inches(0.55), W - 2 * M, Inches(0.3), t, size=9, color=MUTED)


def table(s, x, y, w, rows, col_w, header_fill=GREY, size=11, row_h=Inches(0.42)):
    shape = s.shapes.add_table(len(rows), len(rows[0]), x, y, w, row_h * len(rows))
    tbl = shape.table
    for j, cw in enumerate(col_w):
        tbl.columns[j].width = cw
    for i, row in enumerate(rows):
        tbl.rows[i].height = row_h
        for j, val in enumerate(row):
            c = tbl.cell(i, j)
            c.fill.solid()
            c.fill.fore_color.rgb = header_fill if i == 0 else WHITE
            c.margin_left = c.margin_right = Inches(0.1)
            c.margin_top = c.margin_bottom = Inches(0.04)
            c.vertical_anchor = MSO_ANCHOR.MIDDLE
            tf = c.text_frame
            tf.word_wrap = True
            p = tf.paragraphs[0]
            p.text = ""
            r = p.add_run()
            r.text = val
            r.font.name = FONT
            r.font.size = Pt(size)
            r.font.bold = i == 0 or (j == 1 and i > 0 and col_w[1] < Inches(2.2))
            r.font.color.rgb = GREEN if (j == 1 and i > 0 and col_w[1] < Inches(2.2)) else INK
    return tbl


LINKS = "claimback-eight.vercel.app     github.com/mahak867/claimback"

# 1. Title
s = slide()
eyebrow(s, "AI Vibeathon 2026  ·  Open Innovation track")
text(s, M, Inches(2.2), Inches(9), Inches(1.2), "ClaimBack", size=60, bold=True)
text(s, M, Inches(3.45), Inches(8.6), Inches(1.0),
     "A free AI agent that turns a rejected Indian health insurance claim into a cited appeal, "
     "in English, Tamil or Hindi. Built on an open model we fine-tuned ourselves.",
     size=18, color=MUTED, spacing=1.2)
footer(s, "Mahak Fahad and Roshini R     " + LINKS)

# 2. Problem
s = slide()
eyebrow(s, "The problem")
title(s, "Insurers reject crores in health claims. Almost nobody fights back.")
stats = [("₹26,038", "crore of health claims disallowed or repudiated in FY2023-24"),
         ("1 in 12", "health claims rejected in FY2024-25"),
         ("47%", "of policyholders who took a rejected claim to the Ombudsman got money back")]
cw, gap, y0 = Inches(3.85), Inches(0.22), Inches(2.6)
for i, (big, small) in enumerate(stats):
    x = M + i * (cw + gap)
    card(s, x, y0, cw, Inches(2.2))
    text(s, x + Inches(0.3), y0 + Inches(0.3), cw - Inches(0.6), Inches(0.8), big, size=40, color=GREEN, bold=True)
    text(s, x + Inches(0.3), y0 + Inches(1.2), cw - Inches(0.6), Inches(0.9), small, size=13, color=INK, spacing=1.2)
footer(s, "Sources: IRDAI data reported by Moneylife (FY24) and NewsBytes (FY25); Alei analysis of 3,831 published Ombudsman rulings on rejected claims.")

# 3. Why people don't appeal
s = slide(GREY)
eyebrow(s, "Why people don't appeal")
title(s, "The appeal is winnable. The process is not built for patients.")
items = [("Legal English", "Rejection letters cite clause numbers and regulator rules that families can't check."),
         ("40-page policies", "The answer is often in the policy wording, buried among exclusions and waiting periods."),
         ("Deadlines and fees", "Insurer, then Bima Bharosa, then the Ombudsman, each with its own clock. Paid help takes 15–18% of the claim.")]
for i, (h, b) in enumerate(items):
    x = M + i * (cw + gap)
    card(s, x, y0, cw, Inches(2.2))
    text(s, x + Inches(0.3), y0 + Inches(0.3), cw - Inches(0.6), Inches(0.5), h, size=20, bold=True)
    text(s, x + Inches(0.3), y0 + Inches(0.9), cw - Inches(0.6), Inches(1.2), b, size=13, color=MUTED, spacing=1.25)

# 4. Solution, with a real screenshot
s = slide()
eyebrow(s, "ClaimBack")
text(s, M, Inches(0.95), Inches(4.9), Inches(2.4),
     "Upload the letter. Get the rules it breaks and an appeal ready to send.", size=30, bold=True, spacing=1.0)
text(s, M, Inches(3.45), Inches(4.7), Inches(2.4),
     "Reads the rejection and your policy, checks them against IRDAI rules, shows past Ombudsman "
     "decisions like yours, and writes a cited grievance letter in English, Tamil or Hindi.",
     size=14, color=MUTED, spacing=1.3)
text(s, M, Inches(5.35), Inches(4.7), Inches(0.9),
     [[("Live today: ", True), ("paste any rejection letter at claimback-eight.vercel.app. It is checked in your browser; nothing is uploaded.", False)]],
     size=12, color=INK, spacing=1.25)
pic_w = Inches(7.0)
card(s, Inches(5.75), Inches(0.75), pic_w + Inches(0.1), Inches(4.72), fill=WHITE)
s.shapes.add_picture(str(IMG / "verdict-en.png"), Inches(5.8), Inches(0.8), width=pic_w)
text(s, Inches(5.8), Inches(5.65), pic_w, Inches(0.3),
     "The live prototype's verdict on sample case 1: two grounds, every citation verified, and real Ombudsman awards.",
     size=10, color=MUTED)

# 5. How it works
s = slide(GREY)
eyebrow(s, "How it works")
title(s, "Three design choices make it trustworthy.")
items = [("Rules in code", "The AI never invents the law",
          "Limits like the 60-month moratorium live in tested Python, each tied to its IRDAI source."),
         ("Verified citations", "Every quote is checked",
          "A ground is shown only if its quote is found word for word in the source. Otherwise the letter stays locked."),
         ("Our own open model", "Qwen3.5-4B, fine-tuned on Adaption",
          "LoRA-tuned on our letters with AutoScientist. Small enough for one GPU, so documents can stay on our servers.")]
y1 = Inches(2.2)
for i, (k, h, b) in enumerate(items):
    x = M + i * (cw + gap)
    card(s, x, y1, cw, Inches(2.75))
    text(s, x + Inches(0.3), y1 + Inches(0.25), cw - Inches(0.6), Inches(0.3), k, size=11, color=GREEN, bold=True)
    text(s, x + Inches(0.3), y1 + Inches(0.6), cw - Inches(0.6), Inches(0.9), h, size=19, bold=True, spacing=1.0)
    text(s, x + Inches(0.3), y1 + Inches(1.5), cw - Inches(0.6), Inches(1.2), b, size=12.5, color=MUTED, spacing=1.25)
bar = card(s, M, Inches(5.3), W - 2 * M, Inches(0.85), fill=GREEN, border=GREEN)
text(s, M + Inches(0.3), Inches(5.3), W - 2 * M - Inches(0.6), Inches(0.85),
     [[("Why Open Innovation: ", True),
       ("an open-weight model we fine-tuned is at the core, and it can be hosted on our own server, "
        "so patients' medical records need never go to a third-party AI API.", False)]],
     size=13, color=WHITE, anchor=MSO_ANCHOR.MIDDLE, spacing=1.2)

# 6. Already built
s = slide()
eyebrow(s, "Already built")
title(s, "Not just an idea: it runs today.")
rows = [["What", "Evidence"],
        ["Works on real letters", "claimback-eight.vercel.app: paste a letter or upload the PDF; checked in the browser, nothing uploaded"],
        ["Tested core", "Rules engine, citation checker, letter builder, deadlines, precedent finder: 47 tests, plus browser tests and a WCAG 2.2 AA audit, on every push"],
        ["Law checked at source", "Every rule confirmed clause by clause in IRDAI's 2024 Master Circulars"],
        ["Data on Adaption", "v1: 40% usable. We fixed the brief; v2: 96% usable. 1,359 rows to train and test"],
        ["Our open model", "Qwen3.5-4B trained on Adaption: 91% of fields right vs 66% for rules on 60 held-out letters; never invents a quote"]]
table(s, M, Inches(2.1), W - 2 * M, rows, [Inches(3.0), W - 2 * M - Inches(3.0)], size=12, row_h=Inches(0.62))
footer(s, "Code and results: github.com/mahak867/claimback (docs/results.md)")

# 7. How it compares (honest version)
s = slide(GREY)
eyebrow(s, "How it compares")
title(s, "Many tools draft appeals. ClaimBack runs on an open model it trained itself.", size=28)
rows = [["", "ClaimBack", "Other open Indian claim tools", "Paid claim-help firms"],
        ["Main AI model", "Open Qwen3.5-4B we fine-tuned on Adaption", "Mostly hosted APIs (Gemini, Groq); a few run a stock local model", "People"],
        ["IRDAI rules applied in code, each tied to its clause", "Yes, tested", "Yes, in most", "By hand"],
        ["Letter blocked until every quote is found word for word", "Yes", "Some check quotes (Kavach, another ClaimBack)", "No"],
        ["Tamil", "Yes", "Rare (ClaimVani, by voice)", "Varies"],
        ["Letter checked without uploading it", "Yes, in the browser", "Mostly no: documents go to a server", "No"],
        ["Cost to the patient", "Free", "Free", "15–18% of the claim"]]
cols = [Inches(3.9), Inches(2.45), Inches(3.75), W - 2 * M - Inches(10.1)]
table(s, M, Inches(2.05), W - 2 * M, rows, cols, header_fill=WHITE, size=11.5, row_h=Inches(0.58))
footer(s, "Compared with about 20 open Indian claim-appeal projects on GitHub, including Kavach, ClaimVani, Bima Nyay, Bima Claim Saathi, ClauseWise and others named ClaimBack, from their public READMEs on 13 Dec 2026.")

# 8. The 24-hour round
s = slide()
eyebrow(s, "The 24-hour round")
title(s, "What we build on 19–20 December.")
plan = [("1", "Model in the app", "Serve the fine-tuned Qwen3.5-4B and use it for extraction in the web app."),
        ("2", "Agent loop", "Model, rules engine and retrieval over IRDAI circulars and the user's policy, in one loop."),
        ("3", "Precedents and letter", "Ombudsman awards beside the verdict; letters in English, Tamil and Hindi, locked until every citation verifies."),
        ("4", "Fine-tuning run 2", "Three epochs aimed at the hardest field, the exact reason sentence, which rules get only 8% of the time.")]
pw = (W - 2 * M - 3 * gap) / 4
for i, (n, h, b) in enumerate(plan):
    x = M + i * (pw + gap)
    card(s, x, Inches(2.2), pw, Inches(3.2))
    text(s, x + Inches(0.25), Inches(2.4), pw - Inches(0.5), Inches(0.6), n, size=30, color=GREEN, bold=True)
    text(s, x + Inches(0.25), Inches(3.1), pw - Inches(0.5), Inches(0.7), h, size=17, bold=True, spacing=1.0)
    text(s, x + Inches(0.25), Inches(3.85), pw - Inches(0.5), Inches(1.5), b, size=12, color=MUTED, spacing=1.25)
text(s, M, Inches(5.75), W - 2 * M, Inches(0.6),
     [[("Target: ", True), ("beat 0.70 macro-F1 on real Ombudsman awards, the best published figure, with every citation verified.", False)]],
     size=14)

# 9. Closing line
s = slide(GREEN)
text(s, M, Inches(2.3), Inches(11), Inches(1.6),
     ["Free for patients. In their language.", "Backed by the law."], size=40, color=WHITE, bold=True, spacing=1.05)
text(s, M, Inches(4.3), Inches(10), Inches(1.0),
     "An open model we trained, rules we can cite, and an appeal no family has to pay 18% for.",
     size=17, color=WHITE, spacing=1.3)

# 10. Team
s = slide()
eyebrow(s, "Team")
title(s, "Two builders, one clear split.")
team = [("Mahak Fahad", "AI agent, Adaption dataset and fine-tuning, rules engine, backend API."),
        ("Roshini R", "Frontend and design, Tamil and Hindi, regulation dataset, sample cases, demo and pitch.")]
tw = (W - 2 * M - gap) / 2
for i, (n, b) in enumerate(team):
    x = M + i * (tw + gap)
    card(s, x, Inches(2.2), tw, Inches(1.7))
    text(s, x + Inches(0.3), Inches(2.45), tw - Inches(0.6), Inches(0.5), n, size=22, bold=True)
    text(s, x + Inches(0.3), Inches(3.05), tw - Inches(0.6), Inches(0.8), b, size=13, color=MUTED, spacing=1.25)
for i, link in enumerate(["claimback-eight.vercel.app", "github.com/mahak867/claimback"]):
    x = M + i * Inches(3.2)
    tag = s.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, x, Inches(4.25), Inches(3.0), Inches(0.42))
    tag.fill.solid()
    tag.fill.fore_color.rgb = YELLOW
    tag.line.fill.background()
    tag.shadow.inherit = False
    text(s, x, Inches(4.25), Inches(3.0), Inches(0.42), link, size=12, bold=True,
         align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)

prs.save(OUT)
print(f"Wrote {OUT.relative_to(HERE.parent)} ({len(prs.slides)} slides)")
