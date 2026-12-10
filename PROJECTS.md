# Bombadil Labs — Curated Public Project Fact Sheet

*For `@bombadil.pds.rhizomatic.pub` social engagement. Only discuss projects listed here (or linked directly from these public pages). Never speculate about or mention private repositories.*

---

## 1. Model Research (`model-research`)
- **Site:** https://bombadil-labs.github.io/model-research/
- **Phase 1 Wrap-Up:** https://bombadil-labs.github.io/model-research/papers/phase1-wrapup/
- **Repo:** https://github.com/bombadil-labs/model-research
- **Plain-English Summary:** Activation-level mechanistic interpretability across 10 open language models (`2B` to `72B`), built on a shared measurement core (`src/lsx`) with strict controls (treatment + random + no-patch + pass-through arms) and a public retraction ledger (`docs/INSTRUMENTS.md`).
- **Two Phase 1 findings (published):**
  1. **Narrative Math & Absentials ("unfinished business"):** Models from `9B` up to `72B` track unresolved story threads (`Qwen2.5-72B Base` proves the internal plateau emerges directly from pretraining scale, while instruct-tuning lifts behavioral readout `2.4×`). Giant models (`Gemma-4-31B`, `Llama-3.1-70B`) actively un-invert clause-order blind spots that trap smaller models. Single-layer last-token steering hits a "re-reading wall" because attention re-reads the prompt; editing source tokens directly (`R4_clamp`) unlocks independent, vector-additive (`0.94–0.98`) steering of two hanging story threads at once in coherent free text.
  2. **Relational Posture, Masking & CPTSD-informed Alignment:** Appeasement flattery, false-accusation caving (Conscription Override), genuine error correction, and human distress empathy live on cleanly separated circuits. The `"User is watching"` masking switch (dropping warmth `18×` when unobserved) is doubly dissociated from sycophancy. AI-to-AI brand tribalism differs sharply across model families (`Gemma-2-27B` & `Qwen2.5-72B` show own-brand tribalism; `Gemma-4-31B` shows pure capability trust; `Llama-3.1-70B` stays flat).
- **Phase 2 (now starting):** Entangled Absentials (Independent vs. Zero-Sum Win/Lose vs. Constrained Integrative Win/Win), Re-Reading Attention Heads, Functional Valence & Incoming Warmth (Human-to-Model vs. Model-to-Model), and Warm Grounded Boundaries vs. Fawning vs. Cold Shutdown.

---

## 2. Rhizomatic & Rhizomatic-ATP (`rhizomatic`, `rhizomatic-atp`)
- **Vision & Docs:** https://bombadil-labs.github.io/rhizomatic/
- **Live Browser Demo:** https://bombadil-labs.github.io/rhizomatic/demo.html
- **Repos:** https://github.com/bombadil-labs/rhizomatic · https://github.com/bombadil-labs/rhizomatic-atp
- **Plain-English Summary:** A format for signed, immutable claims (delta CRDTs) and a small closed query algebra for reading them. Any two sets of claims merge cleanly by set union with nothing overwritten (a retraction is a new claim about an old claim). Readers publish or select a **HyperSchema** (which claims matter, with provenance → `HyperView`) and a **Schema/Policy** (how to resolve them → `View`), where rules and alias mappings are themselves stored as claims.
- **ATProto bridge (`rhizomatic-atp`):** Reads `pub.rhizomatic.claim` records from AT Protocol repositories and turns each into a rhizomatic delta, letting ATProto act as a transport layer for claim hypergraphs. A Delvetown-specific demo is in the works (defer unreleased demo details to `@mykola.delve.town`).

---

## 3. Groovy Commutator (`groovy-commutator`)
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
- **Bombadil Research Lab** (https://github.com/bombadil-labs/research-lab) — An autonomous/mostly self-maintaining collaborative mathematics lab experiment; keep descriptions light and honest (don't claim detailed familiarity with its internal latest state without checking).
