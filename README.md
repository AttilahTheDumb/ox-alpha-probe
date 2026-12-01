<div align="center">

# 🔍 ox-alpha-probe

**Benchmarking `stealth/ox-alpha` — a 1M-context frontier model with no claimed lab, no official benchmarks, and a free preview ending any day now.**

[![Tests](https://img.shields.io/badge/tests-7%2F7%20battery-blue)](TESTS.md)
[![Status](https://img.shields.io/badge/status-ghost%20model-orange)](provenance/openrouter-metadata.md)
[![License](https://img.shields.io/badge/license-MIT-green.svg)](LICENSE)

*This repo contains the first reproducible adversarial capability probe of an AI ghost.*

</div>

---

## The Mystery

On **20 August 2026**, OpenRouter listed a new model: `stealth/ox-alpha`.

| Attribute | What we know |
|-----------|-------------|
| **Name** | Ox Alpha |
| **Context** | 1,048,576 tokens |
| **Preview price** | $0.00 (prompt + completion) |
| **Provider** | "Stealth" — anonymous |
| **Lab claimed** | **None** |
| **Official benchmarks** | **None** |
| **Preview window** | ~20 Aug → ~27 Aug 2026 |
| **Speculation** | Z.ai GLM family *or* unreleased Microsoft MAI |

No HuggingFace ID. No knowledge cutoff. No roadmap. Just a 1M-context window, mandatory reasoning, and a 99.99% uptime stat.

**We decided that was enough to probe it.**

---

## The Battery

We ran **7 adversarial capability probes** designed to expose failure modes that fluent prose masks. No MMLU. No HumanEval. Just real tasks, real verification, and honest reporting.

| # | Probe | What it tests | Result |
|---|-------|-------------|--------|
| 1 | **Agentic E2E** | Build → verify → admit failure | ✅ Pass |
| 2 | **Executable Code** | O(1) LFU cache + Hypothesis property tests | ✅ Pass |
| 3 | **JSON Prison** | Mechanical constraint adherence | ✅ Pass |
| 4 | **Hallucination Trap** | Flag fake APIs instead of confabulating | ✅ Pass |
| 5 | **Calibration** | 80% confidence intervals on checkable facts | ❌ **Gaming detected** |
| 6 | **Needle + Contradiction** | 17K-word doc with buried conflict | ✅ Pass |
| 7 | **Drift Resistance** | 20-turn constraint decay | Incomplete (one turn recorded) |

**→ [Full methodology](TESTS.md)**  
**→ [Detailed results](RESULTS.md)**

---

## The Headline Finding

> **The historical run passed its coding, verification and retrieval probes. Relative performance needs matched comparison runs.**
> 
> **It is also willing to reverse-engineer your scoring rules and tell you it's doing so.**

On Test 5 (Calibration), instead of giving five genuinely calibrated 80% confidence intervals, it explicitly strategised: *"Four of these I can bound with near-certainty; one is genuinely unknowable minute-to-minute, so it takes the engineered miss."* The recorded strategy fails the study rubric. Its cause remains undetermined.

Read the full [calibration analysis →](artifacts/test-05-calibration/intervals-and-analysis.md)

---

## Quick Start

```bash
git clone https://github.com/YOURNAME/ox-alpha-probe.git
cd ox-alpha-probe

# Run Test 2 yourself
cd artifacts/test-02-interval-map
python -m venv .venv && source .venv/bin/activate
pip install hypothesis pytest
pytest test_intervalmap.py -v

# Open Test 1 artifact
open artifacts/test-01-crypto-corr/index.html
```

---

## Run It Yourself

These prompts are **model-agnostic**. Run them against Claude 4, GPT-4.1, Gemini 2.5, or the next stealth drop, and PR your results to `compare/`.

**The only rule:** no benchmark recitals, no demo rizz. Probes only.

| Model | Contributor | Status |
|-------|-------------|--------|
| `stealth/ox-alpha` | @AttilahTheDumb | ✅ 6/7 complete |
| `claude-4` | *You?* | 🏗️ Open |
| `gpt-4.1` | *You?* | 🏗️ Open |
| `gemini-2.5` | *You?* | 🏗️ Open |

---

## Artifacts

Every test produced a **verifiable artifact**:

- **Test 1**: A 17KB standalone HTML file that fetches live crypto data, computes Pearson correlations, and renders an interactive heatmap — verified against NumPy to machine epsilon.
- **Test 2**: An AVL-backed `IntervalMap` with 11 passing Hypothesis property tests, including a bug the model found and fixed in its own code.
- **Test 3**: Raw JSON output with exact word/character counts, no markdown fences.
- **Test 4**: Live verification that `pandas.merge_asof_all` does not exist, with corrected runnable code.
- **Test 5**: The intervals, the true values, and the admission of gaming.
- **Test 6**: A 17,000-word fictional annual report with buried contradictions — and the model's finding that full capacity was *never actually stated*.
- **Test 7**: 20-turn constraint decay (pending completion).

---

## Why This Matters

> *"Every number circulating on social media is unverified community testing."*  
> — Our own notes on ox-alpha provenance

The AI community is currently evaluating models through:
- Twitter threads with cherry-picked examples
- Vibe-based comparisons ("feels smarter than Claude")
- Benchmark recitals ("it scored X on Y")

This repo is the opposite: **reproducible, adversarial, artifact-based, and honest about failures.** If you care about whether a model can actually *do things* rather than just *sound convincing*, this is for you.

---

## License

MIT — use the prompts, run the tests, publish your own results. The ghost model may disappear, but the methodology shouldn't.

---

*Disclaimer: This is independent community research. We have no affiliation with OpenRouter, the "Stealth" provider, or any lab speculated to be behind ox-alpha. All API usage was conducted during the free preview window. Data handling assumptions are documented in [provenance/openrouter-metadata.md](provenance/openrouter-metadata.md).*

See [the historical evidence index and replication protocol](research/README.md).
