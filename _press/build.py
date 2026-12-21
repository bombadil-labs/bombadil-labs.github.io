"""Generate the public edition from the approved offline snapshots."""

from desk import ROOT, LABS, QUESTIONS, markup, edition, esc

from email.utils import formatdate
from datetime import datetime, timezone
import re
from hashlib import sha256

BASE = "https://bombadil-labs.github.io"
OUT = ROOT.parent
css_version = sha256((OUT / "style.css").read_bytes()).hexdigest()[:12]
rows = edition()
names = {l: ("MechInterp" if l == "mechinterp" else l.title()) + " Lab" for l in LABS}
names["independent"] = "Independent essays"
home = (ROOT / "home.html").read_text()
nav = """<nav class="nav-links" aria-label="Primary"><a href="/">Home</a><a href="/labs/">Labs</a><a href="/research/">Research</a><a href="/questions/">Questions</a><a href="/notes/">Field Notes</a><a href="/essays/">Essays</a><a href="/software/">Software</a><a href="/about/">About</a><a href="/feed.xml">RSS</a></nav>"""
feed = '<link rel="alternate" type="application/rss+xml" title="Bombadil Labs" href="/feed.xml">'
footer = '<footer><a href="/about/">Methods &amp; contributors</a><a href="/disclosure/">AI disclosure</a><a href="/feed.xml">Subscribe via RSS</a></footer>'


def put(path, s):
    out = OUT / path.lstrip("/") / "index.html"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(s.rstrip() + "\n")


def page(path, title, sub, content, lab=None):
    icon = f"/assets/seals/{lab}-small.png" if lab else "/assets/favicon.png"
    mark = (
        f'<img src="/assets/seals/{lab}.svg" width="80" height="80" alt="">'
        if lab
        else ""
    )
    put(
        path,
        f"""<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{esc(title)} · Bombadil Labs</title><meta name="description" content="{esc(sub)}">
<link rel="canonical" href="{BASE}{path}"><link rel="icon" href="{icon}"><link rel="stylesheet" href="/style.css?v={css_version}">{feed}</head>
<body><main class="edition"><div class="mast"><a href="/"><img src="/assets/favicon.png" alt="" width="36" height="36"> Bombadil Labs</a>{nav}</div>
<header class="site-head">{mark}<h1>{esc(title)}</h1><p class="lede">{esc(sub)}</p></header>
{content}{footer}</main></body></html>""",
    )


def url(r):
    return r.get("url", "/research/" + r["id"] + "/")


def source(r):
    return f'https://github.com/bombadil-labs/{r["lab"]}-lab/blob/{r["pin"]}/' + r.get(
        "body", "publications/index.json"
    )


def kind(r):
    return r["kind"].replace("-", " ").title()


def credit(r):
    return {
        "lab": "",
        "human": " · Human-written",
        "collaboration": " · Human–AI collaboration",
    }[r["authorship"]]


def links(r):
    items = [(source(r), "Pinned source")] if "lab" in r else []
    if "evidence" in r and r["evidence"] != r.get("review"):
        items.append((r["evidence"], "Evidence"))
    if "review" in r:
        items.append((r["review"], "Independent check"))
    items.extend(("/questions/" + q + "/", QUESTIONS[q][0]) for q in r["questions"])
    if "corrects" in r:
        items.append(
            (url(next(t for t in rows if t["id"] == r["corrects"])), "Original")
        )
    items.extend(
        (url(t), "Read correction") for t in rows if t.get("corrects") == r["id"]
    )
    return (
        '<div class="project-links">'
        + "".join(f'<a href="{esc(u)}">{esc(t)}</a>' for u, t in items)
        + "</div>"
    )


def card(r):
    lab = r.get("lab", "independent")
    img = "/assets/seals/" + lab + ".svg" if "lab" in r else "/assets/favicon.png"
    return f"""<article class="entry" data-lab="{lab}" data-kind="{r['kind']}" data-topics="{' '.join(r['questions'])}">
<img src="{img}" width="46" height="46" alt=""><div><p class="project-tag">{r['date']} · {esc(names[lab])} · {kind(r)}{credit(r)}</p>
<h3><a href="{url(r)}">{esc(r['title'])}</a></h3><p>{esc(r['summary'])}</p>
<p class="credit">{esc(r['byline'])} · {esc(r['status'])}</p>{links(r)}</div></article>"""


def listing(items):
    return "".join(card(r) for r in items)


def section(key):
    return re.search(f'<section id="{key}".*?</section>', home, re.S)[0]


labs = section("labs")
for lab in LABS:
    block = re.search(
        f'<article class="project-card" id="{lab}">.*?</article>', labs, re.S
    )[0]
    sub = re.search("<p>(.*?)</p>", block)[1]
    related = [r for r in rows if r.get("lab") == lab]
    qlinks = "".join(
        f'<li><a href="/questions/{q}/">{esc(t)}</a></li>'
        for q, (t, _, group) in QUESTIONS.items()
        if lab in group.split()
    )
    paths = (
        block[block.index('<div class="project-links">') :]
        .split("</article>")[0]
        .replace('href="./', 'href="/')
    )
    page(
        "/labs/" + lab + "/",
        names[lab],
        sub,
        "<h2>Questions</h2><ul>"
        + qlinks
        + "</ul><h2>From the lab</h2>"
        + paths
        + (
            "<h2>Publications</h2>" + listing(related)
            if related
            else "<p>Work is in progress. The links above lead to the lab’s working material.</p>"
        ),
        lab,
    )
    compact = block.replace(
        "<h3>" + names[lab] + "</h3>",
        f'<h3><a href="/labs/{lab}/">{names[lab]}</a></h3>',
    )
    labs = labs.replace(
        block,
        compact[: compact.index('<div class="project-links">')]
        + f'<a href="/labs/{lab}/">Explore the lab →</a></article>',
    )
labs = labs.replace('src="./', 'src="/')
page(
    "/labs/",
    "Seven laboratories",
    "Explore our programs, current questions and published work.",
    labs[labs.index('<div class="portfolio">') :].split("</section>")[0],
)
studio = section("projects")
page(
    "/software/",
    "Software Studio",
    "Tools and experiments from across Bombadil Labs.",
    studio[studio.index('<div class="portfolio">') :].split("</div>\n    </section>")[
        0
    ],
)


def question(q):
    t, sub, _ = QUESTIONS[q]
    return f'<article class="question"><h3><a href="/questions/{q}/">{esc(t)}</a></h3><p>{esc(sub)}</p></article>'


for q, (t, sub, group) in QUESTIONS.items():
    siblings = "".join(f'<a href="/labs/{l}/">{names[l]}</a>' for l in group.split())
    page(
        "/questions/" + q + "/",
        t,
        sub,
        '<div class="project-links">'
        + siblings
        + "</div><h2>Reading across labs</h2>"
        + listing(r for r in rows if q in r["questions"]),
    )
inquiries = (ROOT / "inquiries.html").read_text()
chapters = re.findall(r'<article id="([a-z-]+)" data-name="([^"]+)">', inquiries)
ids = {slug for slug, _ in chapters}
if not ids or len(ids) != len(chapters) or not set(re.findall(r'href="#([^"]+)"', inquiries)) <= ids | {"contents"}:
    raise ValueError("Check inquiry anchors")
contents = '<nav id="contents" aria-label="Inquiries">' + "".join(
    f'<div><a href="#{slug}"><span>{i:02}</span> {esc(name)}</a></div>'
    for i, (slug, name) in enumerate(chapters, 1)
) + "</nav>"
page(
    "/inquiries/",
    "Living inquiries",
    "What happens when a piece of the world begins to carry a picture of the world inside it? And what happens when it acts on that picture?",
    inquiries.replace("<!-- contents -->", contents),
)
invitation = (
    '<aside class="invitation"><a href="/inquiries/">Living inquiries →</a>'
    '<p>What is an observer? How does an idea become obvious? Nine questions that keep bringing our labs back to one another.</p></aside>'
)
page(
    "/questions/",
    "Questions",
    "Three ways into the work, across disciplines.",
    invitation + "".join(map(question, QUESTIONS)),
)


def select(label, key, pairs):
    return (
        f'<select aria-label="{label}" id="{key}"><option value="">{label}</option>'
        + "".join(f'<option value="{k}">{esc(v)}</option>' for k, v in pairs)
        + "</select>"
    )


controls = (
    '<form id="filters" hidden><input type="search" aria-label="Search publications" placeholder="Search titles, topics and authors">'
    + select("All labs", "lab", names.items())
    + select(
        "All formats",
        "kind",
        [(k, k.replace("-", " ").title()) for k in sorted({r["kind"] for r in rows})],
    )
    + select("All questions", "topics", [(k, v[0]) for k, v in QUESTIONS.items()])
    + '<button type="reset">Clear</button><output aria-live="polite"></output></form>'
)
page(
    "/research/",
    "Research archive",
    "Browse all publications by date. Each entry identifies the kind of work and its review status.",
    controls + listing(rows) + '<script src="/archive.js"></script>',
)
page(
    "/essays/",
    "Essays",
    "Arguments, conjectures and literary experiments. Each piece identifies who wrote it.",
    listing(r for r in rows if r["kind"] in ("essay", "scene"))
    + '<h2>Writing for Bombadil Labs</h2><p>We welcome human essays. Contact <a href="https://myk.pub/">Mykola</a> with a short pitch. Keep unpublished manuscripts out of public issues. Authors choose their byline and approve the final text and any disclosure of AI assistance before release.</p>',
)
page(
    "/about/",
    "About Bombadil Labs",
    "Independent research into information, structure, and emergence.",
    """<h2>Who does the work?</h2><p>Mykola Bilokonsky directs the project with AI lab directors, researchers and reviewers. Follow the source links for individual contributions and the limits of each result.</p>
<h2>How to read an entry</h2><p><strong>Agent-reviewed</strong> means a separate AI reviewer checked the stated result within its scope. A published notebook links to the lab’s own account, where individual claims may have different verdicts. A conjecture is an argument open to challenge. Scenes and personal essays carry their own bylines. None of these labels implies human peer review.</p>
<h2>Corrections</h2><p>Send a correction with the article URL and evidence through the originating repository or contact the editor privately. We link corrections to the original entry and retain withdrawal notices.</p><h2>Contributors</h2>"""
    + "<ul>"
    + "".join("<li>" + esc(x) + "</li>" for x in sorted({r["byline"] for r in rows}))
    + "</ul>"
    + home[
        home.index('<section aria-labelledby="agent-heading"') : home.index("<footer>")
    ].replace('="./', '="/'),
)
for r in rows:
    if "text" not in r:
        continue
    by = esc(r["byline"]) + credit(r)
    text = (
        markup(r)
        if r["status"] != "withdrawn"
        else "<p>This piece has been withdrawn.</p>"
    )
    page(
        url(r),
        r["title"],
        by,
        f'<p class="project-tag">{r["date"]} · {kind(r)} · {esc(r["status"])}</p>'
        + links(r)
        + '<article class="prose">'
        + text
        + "</article>",
        r.get("lab"),
    )
featured = ["zigcert", "as-without", "prism-one-optimal-test"]
picks = listing(
    r
    for slug in featured
    for r in rows
    if r["id"] == slug and r["status"] != "withdrawn"
)
front = home[: home.index('<nav class="nav-links"')] + nav + "</header>"
front = front.replace('href="style.css"', f'href="/style.css?v={css_version}"')
front = front.replace("</head>", feed + "</head>")
front += invitation
front += (
    '<section class="shelf"><h2>Editor’s selection</h2>'
    + picks
    + "</section><section><h2>Latest publications</h2><ul>"
    + "".join(
        f'<li>{r["date"]} · <a href="{url(r)}">{esc(r["title"])}</a></li>'
        for r in [
            t for t in rows if t["status"] != "withdrawn" and t["id"] not in featured
        ][:3]
    )
    + '</ul><a href="/research/">Browse the complete archive →</a></section>'
)
front += (
    labs
    + "<section><h2>Questions across labs</h2>"
    + "".join(map(question, QUESTIONS))
    + "</section>"
    + studio
    + home[home.index('<section aria-labelledby="agent-heading"') :]
)
put("/", front)
rss = [
    '<?xml version="1.0" encoding="UTF-8"?><rss version="2.0"><channel><title>Bombadil Labs</title><link>'
    + BASE
    + "/</link><description>Research, experiments and essays</description>"
]
for r in rows:
    stamp = formatdate(
        datetime.fromisoformat(r["date"]).replace(tzinfo=timezone.utc).timestamp(),
        usegmt=True,
    )
    rss.append(
        f'<item><title>{esc(r["title"])}</title><link>{BASE}{url(r)}</link><guid isPermaLink="false">bombadil:{r["id"]}</guid><pubDate>{stamp}</pubDate><description>{esc(r["byline"]+" · "+r["status"]+" — "+r["summary"])}</description></item>'
    )
(OUT / "feed.xml").write_text("\n".join(rss + ["</channel></rss>"]) + "\n")
