import html, pathlib, shutil

ROOT = pathlib.Path(__file__).parent
SRC = ROOT / "src"
OUT = ROOT / "site"
SECTION = "gen-ai-and-llms"
SECTION_TITLE = "Gen AI and LLMs"

GROUPS = [
    ("Classic NLP and machine learning", [
        ("nlp-feature-engineering", "Feature engineering in traditional NLP",
         "Bag of words, TF-IDF, n-grams, POS tagging and lexicons applied to one sentence, side by side."),
        ("hmm-weather-mood", "Hidden Markov model",
         "Hidden weather states emit observable moods. Play or step through a generated sequence."),
        ("naive-bayes-spam", "Naive Bayes spam classifier",
         "Reads an email word by word and updates P(spam) with each word's evidence."),
        ("svm-spam-2d", "Support vector machine (2D)",
         "Add or remove emails, change C and watch the margin and support vectors respond."),
        ("svm-spam-3d", "Support vector machine (3D)",
         "Three features, a separating plane and its margin slab. Drag to rotate, or view edge-on."),
    ]),
    ("Deep learning and representation learning", [
        ("nlp-deep-learning-venn", "Deep learning models in NLP",
         "Where RNNs, LSTMs and Transformers sit between deep learning and NLP."),
        ("manual-features-vs-deep-learning", "Manual features vs. deep learning",
         "Hand-crafted features feeding a classic model, next to a network that learns its own."),
        ("layered-feature-extraction", "Features built layer by layer",
         "Step through how a deep network builds up “not good at all” into a negative review."),
        ("pretraining-data-flow", "Pretraining data flow",
         "Web pages, books, Wikipedia, code and news streaming into a language model."),
        ("masked-language-modeling", "Masked language modeling",
         "Sentences roll out, about 15% of words are masked, and the model guesses them."),
        ("embeddings-clustering", "Embeddings finding their groups",
         "Words start at random and drift into clusters as training goes on (illustrative)."),
        ("training-sentences-nudge-embeddings", "Training sentences nudge embeddings",
         "Each sentence's error moves the words it blames. Step through or auto-play (illustrative)."),
        ("word2vec-skipgram-training", "Word2Vec, trained live",
         "Real skip-gram training with negative sampling on 20 sentences, one nudge at a time."),
        ("e-matrix-vs-contextual-embedding", "E matrix vs. contextual embeddings",
         "Why “bank” gets the same row from E but different vectors after the transformer layers."),
    ]),
    ("Fine-tuning", [
        ("lora-vs-full-finetuning", "LoRA vs. full fine-tuning",
         "Switch between the two on one layer and drag the rank to see trainable parameters."),
    ]),
]

HEAD = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/@tabler/icons-webfont@3/dist/tabler-icons.min.css">
<link rel="stylesheet" href="{rel}assets/theme.css">
<script>
(function(){{var m;try{{m=localStorage.getItem('sim-mode')}}catch(e){{}}
if(!m)m=matchMedia('(prefers-color-scheme: dark)').matches?'dark':'light';
document.documentElement.setAttribute('data-mode',m);}})();
function sendPrompt(){{}}
function openLink(u){{window.open(u,'_blank','noopener')}}
function toggleMode(){{var d=document.documentElement,m=d.getAttribute('data-mode')==='dark'?'light':'dark';d.setAttribute('data-mode',m);try{{localStorage.setItem('sim-mode',m)}}catch(e){{}}}}
</script>
</head>
<body>
<button class="toggle" onclick="toggleMode()" aria-label="Toggle light or dark mode"><i class="ti ti-contrast-2" aria-hidden="true"></i></button>
"""

def page(slug, title, desc, prev, nxt):
    body = (SRC / f"{slug}.html").read_text(encoding="utf-8")
    nav = []
    nav.append(f'<a href="../{prev[0]}/">← {html.escape(prev[1])}</a>' if prev else "<span></span>")
    nav.append(f'<a href="../{nxt[0]}/">{html.escape(nxt[1])} →</a>' if nxt else "<span></span>")
    return (HEAD.format(title=html.escape(f"{title} · {SECTION_TITLE}"), desc=html.escape(desc), rel="../")
            + f'<main class="page">\n<p class="crumb"><a href="../">← {SECTION_TITLE} simulations</a></p>\n'
            + f"<h1>{html.escape(title)}</h1>\n<p class=\"lede\">{html.escape(desc)}</p>\n"
            + f'<div class="stage">\n{body}\n</div>\n<nav class="foot">{nav[0]}{nav[1]}</nav>\n</main>\n</body>\n</html>\n')

def index():
    parts = [HEAD.format(title=f"{SECTION_TITLE} simulations", desc="Interactive teaching simulations for generative AI and large language models.", rel=""),
             f'<main class="page">\n<h1>{SECTION_TITLE}</h1>\n<p class="lede">Interactive simulations for teaching NLP, deep learning and large language models.</p>\n']
    for g, items in GROUPS:
        parts.append(f'<p class="grp">{html.escape(g)}</p>\n<div class="cards">\n')
        for slug, t, d in items:
            parts.append(f'<a class="card" href="{slug}/"><b>{html.escape(t)}</b><span>{html.escape(d)}</span></a>\n')
        parts.append("</div>\n")
    parts.append("</main>\n</body>\n</html>\n")
    return "".join(parts)

if OUT.exists():
    shutil.rmtree(OUT)
sec = OUT / SECTION
(sec / "assets").mkdir(parents=True)
shutil.copy(ROOT / "theme.css", sec / "assets" / "theme.css")
flat = [it for _, items in GROUPS for it in items]
for i, (slug, t, d) in enumerate(flat):
    (sec / slug).mkdir()
    (sec / slug / "index.html").write_text(page(slug, t, d, flat[i-1] if i else None, flat[i+1] if i+1 < len(flat) else None), encoding="utf-8")
(sec / "index.html").write_text(index(), encoding="utf-8")
(OUT / "index.html").write_text('<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><title>Simulations</title><meta http-equiv="refresh" content="0; url=/gen-ai-and-llms/"></head><body><a href="/gen-ai-and-llms/">Gen AI and LLMs simulations</a></body></html>\n', encoding="utf-8")
(OUT / "CNAME").write_text("simulations.ophek.co.il\n")
(OUT / ".nojekyll").write_text("")
missing = {p.stem for p in SRC.glob("*.html")} - {s for s, _, _ in flat}
print("pages:", len(flat), "unlisted src:", missing or "none")
