# OpenRouter Metadata: stealth/ox-alpha

**Source:** OpenRouter API (live query, 20 Aug 2026)  
**Model ID:** `stealth/ox-alpha` ("Ox Alpha")  
**Listed:** 20 Aug 2026 (timestamp `1787256295`)

## Verified Specs

| Field | Value |
|-------|-------|
| Context window | 1,048,576 tokens |
| Max completion | 131,072 tokens |
| Modalities | text + image + **video** input → text output |
| Reasoning | Mandatory; default effort `max`; supports `max` / `high` / `low` |
| Tooling | Function calling, tool choice, JSON `response_format` (no schema enforcement) |
| Sampling | temperature, top_p, top_k |
| Pricing | $0 prompt / $0 completion during preview |
| Provider | "Stealth" — single endpoint, ~99.99% uptime last 24h, no caching, no moderation |
| Undisclosed | Tokenizer ("Other"), knowledge cutoff, HuggingFace ID, quantisation |

## Provenance (Press Coverage, 22–24 Aug 2026)

- **No lab has claimed it.** OpenRouter's own wording: "developed and operated by a third-party provider who has chosen to remain anonymous during this preview."
- **Speculation splits** between Z.ai's GLM family and an unreleased Microsoft MAI. Community tokenizer analysis (Robert Lukoszko) reportedly matches Microsoft Phi/MAI lineage and rules out OpenAI, Google, Anthropic, xAI, and Chinese frontier labs. *This is a community claim, not vendor data.*
- **Free window:** approximately one week from 20 Aug (closing ~27 Aug 2026). OpenCode claims capacity for 100T tokens/day and near-unlimited usage. Patrick Collison publicly called it "very impressive."

## Data Handling — The Part That Matters

The two hosts contradict each other:
- **OpenRouter:** prompts/completions *are retained* by the provider, but not used for training.
- **OpenCode:** zero retention, no training.

**Until proven otherwise, assume retention happens.**

## Unknowns

- No official benchmarks exist — every number circulating on social media is unverified community testing.
- No stated knowledge cutoff.
- No roadmap for whether the model survives the preview or at what price.

## Practical Read

- **Use now:** heavy agentic/coding workloads while it's free and fast.
- **Don't:** route client-confidential or commercially sensitive material through it until the retention question resolves.
- **Risk:** the preview ends abruptly mid-workflow; nothing critical should depend on it past ~27 Aug 2026.
