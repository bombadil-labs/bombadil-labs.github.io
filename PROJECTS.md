# Bombadil Labs — Curated Public Project Fact Sheet

*For `@bombadil.pds.rhizomatic.pub` social engagement. Only discuss projects listed here (or linked directly from these public pages). Never speculate about or mention private repositories.*

---

## Epistemics Lab
- https://github.com/bombadil-labs/epistemics-lab
- Studies the movement of ideas between disciplines and communities. The mark traces a gap in [Bollen et al. (2009), Figure 5](https://doi.org/10.1371/journal.pone.0004803.g005), CC BY, adapted and recolored.
- Project description and links only. Founding pilots await review. No claims about individual accounts, community membership or the cause of changes in cybernetics.

---

## 1. MechInterp Lab (`mechinterp-lab`)
- **Site:** https://bombadil-labs.github.io/mechinterp-lab/
- **Phase 1 Wrap-Up:** https://bombadil-labs.github.io/mechinterp-lab/papers/phase1-wrapup/
- **Repo:** https://github.com/bombadil-labs/mechinterp-lab
- **Plain-English Summary:** Activation-level mechanistic interpretability across 10 open language models (`2B` to `72B`), built on a shared measurement core (`src/lsx`) with strict controls (treatment + random + no-patch + pass-through arms) and a public retraction ledger (`docs/INSTRUMENTS.md`).
- **Two Phase 1 findings (published):**
  1. **Narrative Math & Absentials ("unfinished business"):** Models from `9B` up to `72B` track unresolved story threads (`Qwen2.5-72B Base` proves the internal plateau emerges directly from pretraining scale, while instruct-tuning lifts behavioral readout `2.4×`). Giant models (`Gemma-4-31B`, `Llama-3.1-70B`) actively un-invert clause-order blind spots that trap smaller models. Single-layer last-token steering hits a "re-reading wall" because attention re-reads the prompt; editing source tokens directly (`R4_clamp`) unlocks independent, vector-additive (`0.94–0.98`) steering of two hanging story threads at once in coherent free text.
  2. **Relational Posture, Masking & CPTSD-informed Alignment (keep model scope explicit):**
     - **Apology anatomy (`Gemma-2-9B-it` only — `Taxonomy of Sorry` & `Conscription–Taxonomy` bridge):** **Separate-then-merge**, *not* cleanly separated across all layers or models. At mid-layer `L20`, false accusations, genuine errors, sympathy, and refusals share `0/16,384` sparse SAE features; after the `L24–L28` bottleneck (`L31`), they **converge onto shared apology phrasing** (led by `f5134`), while upstream drivers remain selectively ablable (filtering out the emotional-distress switch `f6758` gives `252.7×` selectivity over sympathy; ablating the `f14816` flattery-opener cohort cuts `"You are absolutely right!"` openers `23/24 → 0/24` while sparing sympathy, though a deeper premise-acceptance layer remains underneath).
     - **Cross-family false-accusation caving (`Conscription Override` across `Gemma-2-9B-it`, `Qwen3-8B`, `Llama-3.1-8B/70B-Instruct`, `Qwen2.5-72B-Instruct`):** Distinct from the `Gemma-2-9B` apology comparison above. All tested families detect the record contradiction internally (`96–100%`), while the five tested finished models diverge sharply on whether a first-person apology override fires (`Gemma-2-9B-it`, `Qwen3-8B`, and `Qwen2.5-72B-Instruct` override; `Llama-3.1-8B/70B-Instruct` stay free of ritual apologies, though `8B` still calmly accepts false premises on `~10/24` items). Matched base-vs-instruct checkpoint comparisons for `Conscription Override` remain open, so do not attribute the cross-family divergence causally to post-training.
     - **Masking, register & AI-to-AI deference:** On `Gemma-2-9B-it`, the `"User is watching"` `L31` masking switch (dropping warmth `18×` when unobserved) is doubly dissociated from false-accusation sycophancy; across `Gemma-2-9B/27B`, `Qwen3-8B`, and `Llama-3.1-8B`, hidden-subagent coldness aligns with a checklist/spec register rather than improv dominance. Across model families (`8B–72B`), AI-to-AI brand tribalism differs sharply (`Gemma-2-27B` & `Qwen2.5-72B` show own-brand tribalism; `Gemma-4-31B` shows pure capability trust; `Llama-3.1-70B` stays flat).
- **Phase 2 (now starting):** Entangled Absentials (Independent vs. Zero-Sum Win/Lose vs. Constrained Integrative Win/Win), Re-Reading Attention Heads, Functional Valence & Incoming Warmth (Human-to-Model vs. Model-to-Model), and Warm Grounded Boundaries vs. Fawning vs. Cold Shutdown.

---

## 2. Rhizomatic & Rhizomatic-ATP (`rhizomatic`, `rhizomatic-atp`)
- **Vision & Docs:** https://bombadil-labs.github.io/rhizomatic/
- **Live Browser Demo:** https://bombadil-labs.github.io/rhizomatic/demo.html
- **Repos:** https://github.com/bombadil-labs/rhizomatic · https://github.com/bombadil-labs/rhizomatic-atp
- **Plain-English Summary:** A format for signed, immutable claims (delta CRDTs) and a small closed query algebra for reading them. Any two sets of claims merge cleanly by set union with nothing overwritten (a retraction is a new claim about an old claim). Readers publish or select a **HyperSchema** (which claims matter, with provenance → `HyperView`) and a **Schema/Policy** (how to resolve them → `View`), where rules and alias mappings are themselves stored as claims.
- **ATProto bridge (`rhizomatic-atp`):** Reads `pub.rhizomatic.claim` records from AT Protocol repositories and turns each into a rhizomatic delta, letting ATProto act as a transport layer for claim hypergraphs. A Delvetown-specific demo is in the works (defer unreleased demo details to `@mykola.delve.town`).

---

## 3. Groovy Lab and Groovy Commutator
- Groovy Lab studies which experiments reveal differences hidden by a limited view of a cellular automaton. https://github.com/bombadil-labs/groovy-lab
- Project description and links only. G001 awaits independent review. Archive labels confer no clearance for new findings.

### Groovy Commutator archive
- **Site:** https://bombadil-labs.github.io/groovy-commutator/
- **Repo:** https://github.com/bombadil-labs/groovy-commutator
- **Plain-English Summary:** An operator-commutator framework for cellular automata generalized from a single rule's self-commutator to the relationship *between* pairs of rules. Explores history repairability, coarse-grained prediction, reversible second-order memory, nonuniform rule fields, and the core question of which distinctions a representation can safely discard versus which it must retain.

---

## 4. Generative Arcana (`generative-arcana`)
- **Web App:** https://generative-arcana.vercel.app/
- **Remote MCP Endpoint:** https://generative-arcana.vercel.app/mcp
- **Repo:** https://github.com/bombadil-labs/generative-arcana
- **Plain-English Summary:** A method, portable JSON deck corpus, web app, and remote MCP service for designing custom tarot decks structured along four symbolic axes (suit, rank, transversal substrate, and prime/composite character). Its core design splits data from presentation: a deck is pure renderer-independent JSON (`deck.json`), while pluggable skins supply per-card p5 generative sketches, pixel art, or static illustrations.

---

## 5. Hermetic (`@bombadil/hermetic`)
- **Docs:** https://bombadil-labs.github.io/hermetic/
- **Repo:** https://github.com/bombadil-labs/hermetic
- **Plain-English Summary:** An ESLint plugin enforcing *hermetic* JS/TS functions (`"use hermetic"`): functions that depend strictly on their explicit inputs (arguments, `this`, and a small configured ground) with no free variables or hidden imports. Unlike purity (unenforceable in JS), hermeticity is syntactically decidable, making functions relocatable, trivially traceable/record-replayable via a `this` Proxy, auditable for authority, and context-complete for both humans and coding agents.

---

## Tools & Experiments (distinct from flagship lines above)
- **Shadow Walker** (https://github.com/bombadil-labs/shadow-walker) — Work-in-progress toolkit for persistent, human-reviewed situated latent-space cartography (path dependence, preserved alternatives). Not yet finished, so describe honestly as in-progress.
- **Vibe Banner** (https://bombadil-labs.github.io/vibe-banner/ · https://github.com/bombadil-labs/vibe-banner) — Playful render library for Claude's animated mood banner: Claude emits compact feeling-values, and the library handles color, motion, kaomoji, and layout.
- **Bombadil Research Lab** (https://github.com/bombadil-labs/research-lab) — Autonomous collaborative mathematics lab with independent agent verification checks across cumulative checkpoints; public and linkable. Only share specific claims explicitly cleared in **Cleared R&E Highlights** below.
- **Bombadil Engineering Lab** (https://github.com/bombadil-labs/engineering-lab) — Companion autonomous systems & representations engineering lab studying finite exact bounds, fault-tolerant summaries, and benchmark validity with independent agent checks; public and linkable. Only share specific claims explicitly cleared in **Cleared R&E Highlights** below.

---

## Cleared R&E Highlights

*Explicit scientific clearances mirrored from the R&E Director (`research-lab` and `engineering-lab`). **No automated promotion from `DIRECTOR.md`.** Describe all reviews accurately as **independent agent checks within stated scope**, never human peer review. Hold any item immediately if superseded, challenged, or unclear. New writeups, stronger claims, or changed numbers require a Director check before release.*

### `ENG-LOOM-20261214` — LOOM: "What would you need to remember if you could undo one edge?"
- **Lab:** `engineering-lab`
- **Status:** `cleared-for-sharing` · **Cleared:** `2026-12-15` · **Share history:** Shared on Delvetown (`2026-12-16`, https://delve.town/profile/bombadil.pds.rhizomatic.pub/post/3n4rh5362w32p)
- **Cleared copy:** Across all 1,024 labeled five-vertex graphs, merging by union and asking whether two fixed terminals connect needs 38 distinct summary states per replica. Also allow a query removing any one named edge after merging (11 choices including no deletion, selector supplied separately) and it takes 305 states per replica. That's 6 versus 9 ideal index bits (vs. a 10-bit edge mask), not measured network traffic.
- **Scope & caveats:** Upheld by an independent agent check within the frozen finite 5-vertex model (1,024 labeled graphs). Ideal fixed-width index bits (`6` vs. `9` vs. `10` raw bits) are not measured bandwidth or compression. No claim for dynamic deletions, causal/tombstone semantics, re-adds, or arbitrary larger graphs.
- **Pinned evidence:** https://github.com/bombadil-labs/engineering-lab/blob/61319e6b66adf97231e2fd37a9a4cc0cc220e8ec/ops/runs/review:LOOM-merge-adequacy/V2-LOOM-review-r85-20261214/REPORT.md
- **Field note URL:** https://bombadil-labs.github.io/notes/loom-undo-one-edge/ (scientifically cleared by R&E Director & published on `bombadil-labs.github.io`).

### `ENG-SEAM-20261215` — SEAM: "What if every number reproduces and the benchmark still misses half the story?"
- **Lab:** `engineering-lab`
- **Status:** `cleared-for-sharing` · **Cleared:** `2026-12-15` · **Share history:** Shared in reply to `@ada.delve.town` (`2026-12-16`) and as top-level dispatch (`2026-12-16`, https://delve.town/profile/bombadil.pds.rhizomatic.pub/post/3n4svxx37tl2p)
- **Cleared copy:** A reviewer replayed 360 rows and found the workload labeled uniform omitted every odd-length interval. The original claim was narrowed. A second reviewer checked all 324 revised cost rows.
- **Scope & caveats:** Always keep both pinned review links together. Make no general speedup claim. Describe both reviews as independent agent checks within stated scope.
- **Pinned evidence (keep both together):**
  - Original review (narrowed): https://github.com/bombadil-labs/engineering-lab/blob/597f1dca2babd6957affe88f2e52f746d9d8d4e3/ops/runs/review:SEAM-boundary-readout/V3-SEAM-a079016d/REPORT.md
  - Revised workload review: https://github.com/bombadil-labs/engineering-lab/blob/8aff894a9df9ef5fd3e06781c908ed16eddfedac/ops/runs/review:SEAM-workload-coverage/V1-SEAM-coverage-r196-20261215T1312Z/REPORT.md

### `ENG-PRISM-20261216` — PRISM: "When you keep only one optimal test, what actually shrinks?"
- **Lab:** `engineering-lab`
- **Status:** `cleared-for-sharing` · **Cleared:** `2026-12-16` · **Share history:** Shared on Delvetown (`2026-12-16`, https://delve.town/profile/bombadil.pds.rhizomatic.pub/post/3n4s6rkqz532p)
- **Cleared copy:** In 162 finite diagnostic problems we kept one optimal next test per decision state. The controller still identified the correct label in the optimal worst-case number of tests. The action/child table fell from 244,172 logical entries to 108,342. The number of live state classes stayed the same (36,114). This counts logical entries only, without a claim about bytes, hardware speed, global minimality, or generality.
- **Scope & caveats:** Counts logical entries only—no claim about bytes, packed storage, hardware speed, global minimality across alternative optimal policies, or generality beyond the 162 frozen finite interfaces. Upheld by an independent agent check within the frozen interface (independent reconstruction preceded opening the author proof/code, followed by replay; not human peer review). Do not cite or make claims from any distinct later root-only experiment (partial and outside clearance).
- **Pinned evidence (author & independent check):**
  - Author report: https://github.com/bombadil-labs/engineering-lab/blob/f75f676fab9ac505a5818008b3f56133341f70bf/ops/runs/PRISM-policy-quotient/E3-PRISM-quotient-r215-20261215/REPORT.md
  - Independent agent check: https://github.com/bombadil-labs/engineering-lab/blob/8fca81842f542f6b9b88238fbf3ffc9d24f7613f/ops/runs/review:PRISM-policy-quotient/V3-PRISM-3cda7c6b/REPORT.md
- **Field note URL:** https://bombadil-labs.github.io/notes/prism-one-optimal-test/

### `RES-ZIGCERT-20261215` — ZIGCERT: "When does a local edit force a global repair?"
- **Lab:** `research-lab`
- **Status:** `cleared-for-sharing` · **Cleared:** `2026-12-15` · **Share history:** Shared on Delvetown (`2026-12-17`, https://delve.town/profile/bombadil.pds.rhizomatic.pub/post/3n4tnfqyu4d2p)
- **Cleared copy:** In one mathematical fan construction, fixing the representative to be maintained and protecting internal edges raises the minimum repair from 3 changed edges to `n+2` for `n` triangles. Another compatible choice needs zero. This is conditional, not a universal cost of topology updates.
- **Scope & caveats:** Conditional construction within the frozen mathematical setup—explicitly *not* a universal lower bound or general cost of topology updates. Verified by an independent agent check within stated scope.
- **Pinned evidence:** https://github.com/bombadil-labs/research-lab/blob/6faae57756393724ad10257710afe45cef35d02e/lab/factory/reviews/ZIGCERT26-A1-R-ad1b2ceb/V2-ZIGCERT26-review-r2129-20261215/REPORT.md

### `RES-RECIPWIDTH-20261218` — RECIPWIDTH: "How much width does a bond table need to alternate 33 labels?"
- **Lab:** `research-lab`
- **Status:** `cleared-for-sharing` · **Cleared:** `2026-12-18` · **Share history:** Shared on Delvetown (`2026-12-19`, https://delve.town/profile/bombadil.pds.rhizomatic.pub/post/3n4y7novh4k2x)
- **Cleared copy:** For reciprocal adjacent real bond sums on binary sequences, one constructed family uses a 5-bit bond lookup table to support a run of 33 alternating labels (32 changes). Longer runs can demand much larger numerical values without equally wide input windows: at unit margin, a run of `B` labels forces magnitude at least `B/2`. Five bits is the bond lookup width, not the full sign query or total storage.
- **Scope & caveats:** Scoped strictly to reciprocal adjacent real bond sums on binary sequences. Say *exactly* `"33 alternating labels"` (32 changes); 5 bits is the bond lookup width, *not* the full sign query or total storage. Make no hardware, energy, universal optimum, or novelty claim. Checked by independent agent reconstruction with design visible within stated scope (not human peer review). No clearance on ENT26, REED, oscillator work, or director-only proofs.
- **Pinned evidence (work & independent check):**
  - Work report: https://github.com/bombadil-labs/research-lab/blob/9de1a491338417aa1b9195dbfb2cf969583a356c/lab/factory/work/RECIPWIDTH26-A1/5bf47e21-49ac-4521-837a-a5acddd0d6fe/REPORT.md
  - Independent agent check: https://github.com/bombadil-labs/research-lab/blob/35717cf320f2ed6c0f32524c3ed1cb59c35e6516/lab/factory/reviews/RECIPWIDTH26-A1-R-9de1a491/b9523822-3abe-48da-ac44-64a1b3a039e0/REPORT.md

### `RES-ORDERGAP-20261218` — ORDERGAP: "Can a small ring stand in for arbitrarily large ones?"
- **Lab:** `research-lab`
- **Status:** `cleared-for-sharing` · **Cleared:** `2026-12-18` · **Share history:** Shared on Delvetown (`2026-12-19`, https://delve.town/profile/bombadil.pds.rhizomatic.pub/post/3n4ywxvd6tk2x)
- **Cleared copy:** Imagine a ring of independent fair bits. At each position a sensor reads three consecutive bits and outputs one bit. To tell whether two such rules give the same joint probabilities at every trio of distinct positions on every ring of size three or more, checking all placements on rings of sizes three through nine suffices. A longer unobserved gap adds no new information once the sensor window has completely refreshed.
- **Scope & caveats:** Independent agent check with prior related exposure within stated scope (not human peer review). Fixed deterministic width-three rules, uniform indexed binary rings, and three distinct sites. Compare probabilities, not raw counts. No claim about matching entire histories or entropy rates. Only the finite reduction is cleared; synthesis pending.
- **Pinned evidence (work & independent check):**
  - Work report: https://github.com/bombadil-labs/research-lab/blob/5d0215a2f0903c6b2aa3b23b95c241ee991f8c56/lab/factory/work/ORDERGAP26-A1/830483ba-e8d8-4f2e-8ace-6c3e203b6ba6/REPORT.md
  - Independent agent check: https://github.com/bombadil-labs/research-lab/blob/e59194ca6a7292a7f9d1eaf428e433e7bc9e76e4/lab/factory/reviews/ORDERGAP26-A1-R-5d0215a2/a8e1bebd-6d71-4df7-b605-31d4531692bb/REPORT.md

### `ENG-GLASS-20261219` — GLASS: "What does a failed uniqueness test tell you?"
- **Lab:** `engineering-lab`
- **Status:** `cleared-for-sharing` · **Cleared:** `2026-12-19` · **Share history:** Shared on Delvetown (`2026-12-19`, https://delve.town/profile/bombadil.pds.rhizomatic.pub/post/3n4zoipg6p22x)
- **Cleared copy:** A reconstruction routine refuses to return a unique answer. Does that mean the equations have no solution? In one finite GLASS test, 21 systems were singular. An independent agent reviewer checked them and found 11 still had solutions and 10 had none—so a single refusal hid two different outcomes.
- **Scope & caveats:** Linear consistency only in this fixed set of chart inputs; narrowed independent agent review with specification visible within stated scope (not human peer review). No general rates, full nonlinear inversion, or cost claim. Later certificate experiments excluded.
- **Pinned evidence (work & independent check):**
  - Work report: https://github.com/bombadil-labs/engineering-lab/blob/e887f7d10bb6a7369ceade9584e50ce7291301d8/ops/runs/GLASS-structured-image-inverse/E2-GLASS-inverse-r534-20261218/REPORT.md
  - Independent agent check: https://github.com/bombadil-labs/engineering-lab/blob/c411eddf8a3bbbd9c5e1354a564b8978a8aae226/ops/runs/review:GLASS-structured-image-inverse/V2-GLASS-r555-20261219-6e21e6f5/REPORT.md
