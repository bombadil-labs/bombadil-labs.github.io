# Publication desk

Edit the template in _press/home.html for site copy and lab descriptions. The generated pages and RSS are checked in for GitHub Pages. Run from the site root with Python 3.10+ and dependencies from _press/requirements.txt. The build needs no network, credentials or access to private repos. Never place drafts or consent correspondence in this checkout, even on branches. Everything in Git history is public.

## Human essays

Start with a private local directory outside Git. A contributor can also send Markdown and their desired public credit directly to the editor. Keep original submissions private. Do not rewrite or add an AI byline without asking the author.

    umask 077
    python3 _press/desk.py --new ~/writing/my-essay
    python3 _press/desk.py --essay ~/writing/my-essay > ~/writing/preview.html

Between these commands fill in article.md and metadata.json. Use plain CommonMark, HTTPS links and an optional first heading matching the title. Keep the public byline exactly as chosen, including a pseudonym. Choose human or collaboration and describe substantive AI assistance in the agreed credit. Select one or more question IDs from desk.py. Ask the author to approve the preview, public byline, disclosures, reuse rights and date. Explain that the article and source text will be publicly archived in Git and RSS. Keep permission and the preview digest privately. A digest identifies the approved edition, it does not authenticate the author. Do not release future-dated, declined or unanswered proposals.

Only after the author and editor separately agree, run the command below with their matching preview digests. The editor manually attests consent. Any text or metadata change needs a new preview and approvals. The private draft stays private and only the approved snapshot enters the site. No GitHub account is required of the writer.

    python3 _press/desk.py --essay ~/writing/my-essay --author-ok AUTHOR_DIGEST --approve EDITOR_DIGEST --editor "Public editor credit"

## Lab publications

See the [shared contract](https://github.com/bombadil-labs/dispatch/blob/main/PUBLISHING.md). Verify the clone belongs to the named lab and the full SHA is on trusted main. Check clearance, proof, scope, attribution and holds with its director. Use the revision of the index, which may differ from the evidence commit. Compare to the original before approving. For a human byline get the same author permission as above.

    python3 _press/desk.py --lab /path/to/clone research FULL_SHA zigcert
    python3 _press/desk.py --lab /path/to/clone research FULL_SHA zigcert --approve DIGEST --editor "Public editor credit"

The first command prints a preview. Approval stores a public snapshot in sources and an entry in edition.json. Evidence stays with the lab. The legacy notes and MechInterp guides keep their canonical URLs. Only new Markdown articles render at /research/ID/. For a correction use a new record with corrects set to the original ID. Use --replace with the same ID for an approved revision. For a withdrawal immediately stop sharing, replace the text and summary with a safe notice, set status withdrawn, and also change the destination of any externally hosted article at its source. Never silently delete a record. Escalate privacy removals, including cached copies and Git history, separately.

## Release

    python3 _press/build.py
    python3 _press/test_press.py
    node --check archive.js
    git diff --check

Review the byline, links, RSS, homepage picks and changed files including untracked output before committing the release. Push to main and check public URLs. A publication does not authorize social posting. Keep the PR director's separate clearance and cadence. Scope the editorial selection in build.py and keep permanent URLs stable.

## Living inquiries

Edit inquiries.html here and rebuild. Preserve article IDs for inbound links and use plain text in data-name for the generated contents. When an idea changes, date the revision and retain a short account of what changed our minds. Link published work directly. Keep unpublished evidence and private conversations out of this public notebook. These editorial updates do not create research records or RSS entries.
