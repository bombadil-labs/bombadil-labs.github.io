"""Offline release desk. Nothing here commits, pushes, or reads private intake."""

import argparse, datetime, hashlib, json, re, subprocess
from pathlib import Path
from html import escape as esc
from markdown_it import MarkdownIt

ROOT = Path(__file__).resolve().parent
LABS = "research engineering mechinterp groovy epistemics narrative history".split()
KINDS = "dispatch field-note paper essay study synthesis correction scene guide".split()
QUESTIONS = {
    "preservation": (
        "What must survive a change?",
        "A smaller representation can answer today’s question. Can it still answer after a merge, a deletion or a change of plan?",
        "research engineering groovy",
    ),
    "observation": (
        "How does a world get inside an observer?",
        "A bell sounds on stage. A model reads a story. A historian opens a letter. What could each observer know, and what has already been lost?",
        "narrative history groovy epistemics mechinterp",
    ),
    "measurement": (
        "What would change our minds?",
        "A probe can detect a signal without showing that a system uses it. Which controls distinguish a cause from a trace?",
        "mechinterp engineering epistemics research",
    ),
}


def require(ok, reason):
    if not ok:
        raise ValueError(reason)


def digest(record):
    return hashlib.sha256(
        json.dumps(record, sort_keys=True, ensure_ascii=False).encode()
    ).hexdigest()


def validate(r):
    fields = set(
        "id date kind title summary questions status byline authorship release".split()
    )
    require(
        fields
        <= r.keys()
        <= fields
        | {"body", "url", "text", "evidence", "review", "lab", "pin", "corrects"},
        "unexpected or missing fields",
    )
    for k in r.keys() - {"questions"}:
        require(isinstance(r[k], str) and r[k].strip(), k)
    require(re.fullmatch("[a-z0-9]+(?:-[a-z0-9]+)*", r["id"]), "slug")
    require(r["kind"] in KINDS and r["release"] == "approved", "release")
    require(datetime.date.fromisoformat(r["date"]).isoformat() == r["date"], "date")
    require(
        isinstance(r["questions"], list)
        and r["questions"]
        and set(r["questions"]) <= QUESTIONS.keys(),
        "questions",
    )
    require(r["authorship"] in ("human", "lab", "collaboration"), "authorship")
    require(
        r["status"]
        in (
            "agent-reviewed",
            "published notebook",
            "original scene",
            "conjecture",
            "essay",
            "correction",
            "withdrawn",
            "commentary",
        ),
        "status",
    )
    if r["kind"] == "correction":
        require("corrects" in r and r["status"] == "correction", "correction target")
    else:
        require("corrects" not in r, "correction kind")
    if r["kind"] in ("study", "field-note", "dispatch", "paper", "synthesis", "guide"):
        require(
            r["status"] in ("agent-reviewed", "withdrawn")
            or (
                r["status"] == "published notebook"
                and r.get("lab") == "mechinterp"
                and "url" in r
            ),
            "scientific review",
        )
    for k in ("evidence", "review"):
        if k in r or r["status"] == "agent-reviewed":
            require(
                re.fullmatch(
                    r"https://github.com/bombadil-labs/[a-z-]+/blob/[a-f0-9]{40}/[^\s]+",
                    r.get(k, ""),
                ),
                k,
            )
    if "lab" in r:
        require(r["lab"] in LABS and re.fullmatch("[a-f0-9]{40}", r["pin"]), "source")
    else:
        require(
            r["kind"] == "essay"
            and r["authorship"] in ["human", "collaboration"]
            and "text" in r
            and not {"pin", "body"} & r.keys(),
            "author essay",
        )
    if "text" in r:
        require("lab" not in r or "body" in r, "lab article needs a source path")
    require(("text" in r) != ("url" in r), "need exactly one destination")
    if "url" in r:
        require(
            re.fullmatch("/(?:notes|mechinterp-lab/papers)/[a-z0-9-]+/", r["url"]),
            "legacy route",
        )
    if "body" in r:
        require(re.fullmatch(r"(?:[\w-]+/)+[\w-]+\.md", r["body"]), "path")


def markup(r):
    md = MarkdownIt("commonmark", {"html": False})

    def links(tokens, idx, options, env):
        token = tokens[idx]
        u = token.attrGet("href")
        if u == "../studies/001-the-bell/SCENE.md" and r["id"] == "as-without":
            u = "/research/the-bell/"
        elif u == "README.md" and r["id"] == "the-bell":
            u = f'https://github.com/bombadil-labs/narrative-lab/blob/{r["pin"]}/studies/001-the-bell/README.md'
        require(
            u.startswith("https://")
            or re.fullmatch("/[a-z0-9/-]+", u)
            and not u.startswith("//"),
            "use HTTPS or absolute site links",
        )
        return '<a href="' + esc(u) + '">'

    md.renderer.rules["link_open"] = links
    md.disable("image")
    return md.render(r["text"].removeprefix("# " + r["title"] + "\n"))


def from_lab(repo, lab, pin, slug):
    def get(path):
        return subprocess.check_output(
            ["git", "-C", repo, "show", pin + ":" + path], text=True
        )

    require(lab in LABS and re.fullmatch("[a-f0-9]{40}", pin), "pin")
    rows = [x for x in json.loads(get("publications/index.json")) if x["id"] == slug]
    require(len(rows) == 1, "missing or duplicate ID")
    r = rows[0]
    require(not {"pin", "lab", "text"} & r.keys(), "reserved keys")
    r.update(lab=lab, pin=pin)
    if "body" in r:
        require(re.fullmatch(r"(?:[\w-]+/)+[\w-]+\.md", r["body"]), "body path")
        r["text"] = get(r["body"])
    validate(r)
    return r


def edition():
    manifest = json.loads((ROOT / "edition.json").read_text())
    records = []
    for slug, approval in manifest.items():
        require(re.fullmatch("[a-z0-9-]+", slug), "id")
        r = json.loads((ROOT / "sources" / f"{slug}.json").read_text())
        validate(r)
        require(
            slug == r["id"]
            and approval.get("editor")
            and approval["sha256"] == digest(r),
            "editorial approval",
        )
        if r["authorship"] != "lab":
            require(approval.get("author_ok") == digest(r), "author approval")
        records.append(r)
    for r in records:
        if "corrects" in r:
            require(
                r["corrects"] in manifest and r["corrects"] != r["id"],
                "unknown correction target",
            )
    return sorted(records, key=lambda r: r["date"], reverse=True)


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--lab", nargs=4, metavar=("CLONE", "LAB", "COMMIT", "ID"))
    ap.add_argument("--essay", type=Path)
    ap.add_argument(
        "--new",
        type=Path,
        help="Create a private manuscript folder outside a repository",
    )
    ap.add_argument("--editor")
    ap.add_argument("--approve")
    ap.add_argument("--author-ok")
    ap.add_argument("--replace", action="store_true")
    args = ap.parse_args()
    if args.new or args.essay:
        folder = (args.new or args.essay).resolve()
        require(
            not any((p / ".git").exists() for p in [folder, *folder.parents]),
            "keep manuscripts outside repositories",
        )
    if args.new:
        folder.mkdir(mode=0o700, parents=True, exist_ok=False)
        metadata = dict(
            id="choose-a-slug",
            title="Title",
            byline="Byline",
            date=datetime.date.today().isoformat(),
            summary="Short description",
            questions=["observation"],
            authorship="human",
            kind="essay",
            status="essay",
            release="draft",
        )
        (folder / "metadata.json").write_text(json.dumps(metadata, indent=2) + "\n")
        (folder / "article.md").touch()
        raise SystemExit()
    if args.essay:
        require(
            not args.essay.resolve().is_relative_to(ROOT.parent),
            "keep drafts outside the site",
        )
        r = json.loads((args.essay / "metadata.json").read_text())
        require(not {"lab", "pin", "text", "body", "url"} & r.keys(), "reserved keys")
        r.update(text=(args.essay / "article.md").read_text())
        require(r.get("release") in ("draft", "approved"), "essay stage")
        # Digest represents the proposed release. Preview alone changes no files.
        r["release"] = "approved"
        require(r.get("status") in ("essay", "withdrawn"), "personal essay status")
        validate(r)
    else:
        require(args.lab, "provide --lab or --essay")
        r = from_lab(*args.lab)
    h = digest(r)
    body = markup(r) if "text" in r else esc(r["url"])
    if not args.approve:
        print(
            "<!doctype html><meta charset=utf-8><style>body{max-width:40rem;margin:4rem auto;font:20px/1.6 Georgia}</style>"
        )
        print("<h1>" + esc(r["title"]) + "</h1><p>" + esc(r["byline"]) + "</p>" + body)
        print(
            '<hr><pre style="white-space:pre-wrap">'
            + esc(
                json.dumps(
                    {k: v for k, v in r.items() if k != "text"},
                    ensure_ascii=False,
                    indent=2,
                )
            )
            + "</pre>"
            + h
        )
    else:
        require(
            r["id"] != "choose-a-slug" and r["byline"] != "Byline",
            "replace author placeholders",
        )
        require(
            args.editor and args.editor.strip() and args.approve == h,
            "editor must approve exact preview",
        )
        meta = {"editor": args.editor, "sha256": h}
        if r["authorship"] != "lab":
            require(
                args.author_ok == h, "obtain explicit author approval of this revision"
            )
            meta["author_ok"] = h
        f = ROOT / "edition.json"
        edition()
        manifest = json.loads(f.read_text())
        slug = r["id"]
        require(slug not in manifest or args.replace, "already published")
        if slug in manifest:
            previous = json.loads((ROOT / "sources" / f"{slug}.json").read_text())
            require(
                all(previous.get(k) == r.get(k) for k in ("lab", "url", "authorship")),
                "preserve identity and permalink",
            )
        if "corrects" in r:
            require(
                r["corrects"] in manifest and r["corrects"] != slug, "correction target"
            )
        manifest[slug] = meta
        (ROOT / "sources" / f"{slug}.json").write_text(
            json.dumps(r, ensure_ascii=False, indent=2) + "\n"
        )
        f.write_text(json.dumps(manifest, indent=2) + "\n")
