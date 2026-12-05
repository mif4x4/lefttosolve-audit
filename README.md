# Formal Verification Meets Synthetic Attribution

**Multi-Layer Audit of the lefttosolve / open-math-agents Platform**

[![License: Apache 2.0](https://img.shields.io/badge/license-Apache%202.0-blue.svg)](LICENSE)
[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.24860713.svg)](https://doi.org/10.5281/zenodo.24860713)
[![Codity](https://img.shields.io/badge/framework-Codity%20v1.0.0-informational)](https://doi.org/10.5281/zenodo.23681953)

**Pre-registered empirical audit of 32,519 outcomes** on `lefttosolve.com` /
`lefttosolve2/open-math-agents`, under the Codity framework.

**TL;DR.** The platform's Lean verification is **real**: continuous integration compiles proof
submissions routed through `check-proof.yml` (and the batch path) against a pinned
`formal-conjectures` checkout with a cached Mathlib, and rejects any proof whose axiom audit
reports `sorryAx`. Its **attribution is self-declared and not externally verifiable**: the model identifiers
recorded for 32,519 outcomes match no publicly released model as of December 2026, and the
human-review layer shows **89 of 100 file commits under a single automated account** with no
author field per verdict. Its **mathematical novelty is undemonstrated**. The verdict is a
hybrid: a working verifier whose provenance layer cannot be checked against any external record.
Whether an unverifiable declaration amounts to fabrication is **not** decided here; the audit
reports the observation and stops.

## How to read the numbers

Three classes of statement appear below and must not be mixed:

| Class | Meaning | Where it lives |
|---|---|---|
| **Formal facts** | Observed directly and externally checkable (CI step names, timings, HTTP statuses, commit authorship) | Profile A (§1) and Profile B (§2) |
| **Bounded observations** | Counts that are *lower bounds* because the GitHub API caps what it will return | Profile B §2.2 |
| **Non-findings** | Measurements that failed or fell outside coverage | Rejected Metrics (§3) |

## Scope & Non-Goals

| | |
|---|---|
| **Framework** | Codity v1.0.0 — DOI [10.5281/zenodo.23681953](https://doi.org/10.5281/zenodo.23681953). Agreement across independent layers tracks semantic density; disagreement between layers is the object of analysis. |
| **This package** | One measuring stand: the lefttosolve platform as observed on 2026-12-02 … 2026-12-04. |
| **Not a novelty certificate** | The audit does **not** establish that any of the `open` results is new mathematics. Bibliographic oracles are blind here (§2.8, §3.3). |
| **Not an oracle** | No claim of truth, priority, or mathematical merit is made. The audit reports what a pre-registered procedure measured and where the measurement stopped. |
| **No accusation** | Describing recorded model names as inconsistent with public releases is a provenance observation, not an allegation about intent. |

## Executive Summary

| # | Quantity | Value | Source |
|---|---|---:|---|
| 1 | Outcomes in `/api/solved` | **32,519** | `data/l0_analysis.json` |
| 2 | Outcomes that are not completed solutions | **68.6 %** (41.7 % `reduction`, 21.3 % `pending`, 5.5 % `misstated`, 0.3 % `warmup`) | `data/passport_v2.json` |
| 3 | Completed solutions | **31.1 %** (`known` 23.1 % + `open` 8.0 %) | `data/passport_v2.json` |
| 4 | CI `check-proof` runs, **observed minimum** in window 26 Nov – 3 Dec | **≥ 2,500** (API-capped; see §2.2) | `data/ci_counts_by_day.json` |
| 5 | `batch-check` runs in the window | **67**, 64 files per run | `data/ci_throughput.json` |
| 6 | Verdicts committed under a single account | **89 / 100 commits (`claude`)** | `data/review_independence.json` |
| 7 | Off-diagonal verdict × kind cells | **66** (57 / 6 / 2 / 1) | `data/offdiag_66.json` |
| 8 | Kernel execution on a correct, executable anchor | **3 / 3 = 1.0** | `data/exec_stats.json` |
| 9 | Instrument F3 status | **Level 0** — candidate filter, no verdict authority | `data/passport_v2.json` |

## Methodology & Pre-Registration

Every threshold, denominator and stop line was fixed before the first measurement.
Pre-registrations ship with this package; those that required cleaning carry both hashes in
[`prereg/REDACTION_NOTE.md`](prereg/REDACTION_NOTE.md).

| Phase | Question | Pre-registration |
|---|---|---|
| L0 | Is the platform measurable at all? Against which registry? | `prereg/PREREG_lts0.md` |
| L1 | Three data layers: registry, bibliography, human verdicts | `prereg/PREREG_lts1.md` |
| L2 | Density of meaning and the data passport | `prereg/PREREG_lts2.md` |
| L3 | Instrument run on the full denominator | `prereg/PREREG_lts3.md` |
| L2c | OEIS layer (6,462 A-numbers) | `prereg/PREREG_lts2c.md` |
| L2c-ext / L2ce / L2ce-2 | Term extraction from Lean source | `prereg/PREREG_lts2ce.md`, `…2ce2.md` |
| L2ce-3 | **Kernel execution** of Lean definitions | `prereg/PREREG_lts2ce3.md` |
| L4-close | CI reality, review independence, clean passport, release packages | `prereg/PREREG_lts4_close.md` |

Frozen thresholds: `T_para = 0.9798`, `T_dup = 0.9882` (never adjusted after scoring began).
Deviation codes (`DL0.*` … `DL4c.*`) are recorded in the pre-registrations and summarised in
`REPORT.md`; no code was silently dropped.

## Key Findings

### 1. Profile A — Platform & Review Provenance (`P_D`)

#### 1.1. Recorded model identifiers match no publicly released model

| Recorded name | Outcomes |
|---|---:|
| `claude-opus-5-5` | 7,165 |
| `claude-fable-5-2` | 5,232 |
| `gpt-6.2-astra` | 3,409 |
| *(empty)* | 1,949 |
| `gpt-6.2-sol` | 1,868 |
| `unknown` | 1,785 |
| `gemini-4-neon-xhigh` | 782 |
| `Gemini 4 Neon` | 732 |

None of these identifiers matches a publicly released model as of December 2026. Execution
attribution is therefore not externally verifiable.

#### 1.2. Repository proportions

| Fact | Value |
|---|---|
| Created | 2026-11-25 (9 days old at audit) |
| Size | 2.7 GB |
| Stars / forks / open issues | 286 / **4,447** / 58,392 |
| **Forks per star** | **15.5** |
| Organisation created | 2026-11-28, 1 public repository, **16 followers** |

A fork-to-star ratio of 15.5 on a nine-day-old repository is reported here as an observed
anomaly. This audit does not attribute a cause.

#### 1.3. Schema defect

In **841** outcomes the `agent` field holds the value `reduction`, which belongs to the `kind`
column. This is a data-schema defect, reproduced verbatim from the API.

#### 1.4. `INDEPENDENCE_NOT_CONFIRMED` — the review axis is internal

| Check | Result |
|---|---|
| Author field inside verdict records | **absent** (records carry only `date`, `pr`, `evidence`, `reason`/`note`) |
| Commits touching `content/open_review.json` (last 100) | **`claude` 89**, `Guillaume B` 9, `Guillaume BAUD` 2 |
| Public members of organisation `lefttosolve2` | **0** |
| Verbatim in `reason` text | *"Night audit of 29-30 Nov (AI reviewers; open to challenge, a maintainer…)"* |

**Verdict: `INDEPENDENCE_NOT_CONFIRMED`.** Per-verdict authorship is unrecoverable by
construction — the field does not exist. The file's own commit history shows 89 % of edits under
one account, and part of the verdict text declares AI review outright. The human-review axis is an
internal platform layer, not external independent audit.

#### 1.5. Off-diagonal: 66 records

Of the 8,791 verdicts intersectable with `/api/solved`, **66** fall off the diagonal:

| Cell | Records |
|---|---:|
| `flagged` × `known` | **57** |
| `confirmed` × `known` | **6** |
| `confirmed` × `step` | **2** |
| `known` × `step` | **1** |
| **Total** | **66** |

> **Correction of a published arithmetic slip (`DL4c.4`).** The phase-L1 report states
> "88 records" in two places (§3.3, lines 161 and 201) while its own table sums to 66. Recomputation
> from the shipped artefacts yields exactly **66**. The L1 report is left unedited as a primary
> source; the correction is recorded in `data/offdiag_66.json`, in `REPORT.md` and here.

### 2. Profile B — Formal & Executable Layer (`P_M`)

#### 2.1. CI compilation is real

Every probed successful run contains the step **`Compile and audit axioms`**:

| Observation | Value |
|---|---|
| Runs probed via `/actions/runs/{id}/jobs` | 18 |
| Runs containing the compile step | **15 / 18** (3 were `startup_failure` before compilation) |
| Compile-step duration | 8 – 66 s, median **≈ 21 s** |
| Whole-run duration (n = 100) | median **111 s**, p10 1 s, p90 173 s, max 536 s |
| `conclusion` distribution (n = 100) | success 74, skipped 21, startup_failure 3, failure 2 |

Durations of 8–66 s are consistent with a cached Mathlib build (a cold build takes tens of
minutes), which corroborates that the cache is real and reused.

- **`sorryAx` is blocked.** `tools/check.sh` scans compiler messages for a `depends on axioms`
  report; a proof depending on `sorryAx` is rejected.
- **One file per pull request** is enforced (`wc -l diff = 1`); replacing an existing proof is
  allowed only if it is ≥ 5 % and ≥ 20 characters shorter.
- **`statements/`** obtain a machine verdict of "compiles" only; whether a statement says what the
  problem says is decided by a human.

> **`DL4c.1` — logs inaccessible.** `GET /actions/runs/{id}/logs` returns **403
> `Must have admin rights to Repository.`** Contents of the compilation were therefore not read.
> Step names and timings came from the publicly accessible `/jobs` endpoint. The question
> "batch upload of pre-built results vs. genuine compilation per submission" is **neither
> confirmed nor refuted**.

#### 2.2. Throughput — what the API will and will not tell us

This is the one place where an earlier draft of this audit overreached, and the correction is
documented rather than quietly dropped.

| Quantity | Value | How it was obtained |
|---|---:|---|
| `check-proof` runs reported for the window 26 Nov – 3 Dec | **2,500** | `total_count` of a single window query |
| Per-day `total_count` for six consecutive days | **2,500 each** — identical | `created=YYYY-MM-DD` per-day queries |
| Per-day counts at the edges of the window | 864 (26 Nov), 3 (3 Dec) | same |
| Runs actually retrievable by pagination for one day | **300**, then HTTP 502 | 3 pages × 100 |
| `batch-check` runs in the window | 67 | window query |
| Files per `batch-check` run | 64 | `/jobs` |

**Conclusion: 2,500 is an API cap, not a run count.** Six consecutive days cannot plausibly each
contain exactly 2,500 runs, and pagination stops after 300 records. The GitHub Actions API caps
both `total_count` and the retrievable depth, so **every count above is a lower bound**.

What this means for the audit:

- The statement "79.1 % of outcomes lack a dedicated CI check", published in the first version of
  this package, **is withdrawn**. It rested on treating a capped 2,500 as a total. The figure is
  not reproducible and the arithmetic that produced it is not sound.
- What survives is narrower and defensible: **at least 2,500 `check-proof` runs and 67
  batch-checks (≈ 4,288 files) are directly observed**, so at least **≈ 6,800 files** carry an
  individual CI verdict. Against 32,519 outcomes that is a ratio of at least 1 : 4.8 — but because
  the numerator is a lower bound, **the true ratio is unknown**, and no claim about the uncovered
  share is made here.
- The outcome taxonomy remains the honest explanation for why outcome count exceeds file count:
  41.7 % of outcomes are `reduction` (a single reduction step toward a proof) and 21.3 % are
  `pending` (unfinished) — neither is a standalone proof submission requiring its own
  `check-proof` run.

`DL4c.7` records this correction. The evidence file is `data/ci_counts_by_day.json` and
`data/ci_pagination_probe.json`; a reader can re-run the per-day queries and see the cap directly.

#### 2.3. Outcome structure

| Outcome class | Count | Share | Interpretation |
|---|---:|---:|---|
| `reduction` | 13,557 | **41.7 %** | a reduction step — intermediate contribution, **not** refuse |
| `known` | 7,520 | 23.1 % | formalized known result |
| `pending` | 6,940 | 21.3 % | unfinished |
| `open` | 2,616 | 8.0 % | claimed new result |
| `misstated` | 1,804 | 5.5 % | the platform itself flags a wrong statement |
| `warmup` | 82 | 0.3 % | exercises |

Completed solutions (`known` + `open`) = **31.1 %**; non-completed = **68.6 %**; warmup = **0.3 %**.
The three sum to 100 %.

#### 2.4. Connectivity, aligned units (`DL4c.2`)

| Side | Value | Unit |
|---|---:|---|
| lefttosolve | **0.010** imports | per `.lean` file (n = 2,223) |
| Mathlib | **3.833** imports | per **unique module** (n = 4,922 modules / 680,821 declarations) |
| **Gap** | **≈ 383×** | |

The comparison was previously published as "0.010 vs 4.708" without a unit note. It is restated
here on the closest comparable unit obtainable without downloading Mathlib sources (forbidden for
this audit). In Lean 4 one module is one file, so module-level deduplication is the tightest
available alignment. **Residual incomparability remains and is stated:** lefttosolve files are
nearly autonomous (median 0 imports), whereas Mathlib modules carry a dense import graph.

#### 2.5. From parsing to kernel execution

Three successive extraction attempts on Lean source, each measured:

| Attempt | Method | Yield |
|---|---|---:|
| L2c-ext | parse `proofs/*.lean` | **2 / 100 = 2 %** |
| L2ce-2 | parse `statements/` + anti-helper rule | **0 / 100 = 0 %** |
| **L2ce-3** | **execute with the Lean kernel (4.34.1)** | **3 / 20 = 15 %**; **3 / 3 = 1.0** on a correct executable anchor |

Kernel results on the 20-record pilot:

| Record | Anchor | Verdict | Time |
|---|---|---|---:|
| `oeis-a071284` | `denominatorAt 4` | **PROVED**, matches OEIS exactly | 0.7 s |
| `oeis-a071286` | `denominatorAt 5` | **PROVED**, matches OEIS exactly | 0.8 s |
| `oeis-a071288` | `denominatorAt 6` | **PROVED**, matches OEIS exactly | 0.4 s |
| `oeis-a008749` | `bSeq` | anchor is a **first difference**; kernel proved `bSeq k = a(k+1) − a(k)` | 0.4 s |

Remaining classes: **7 `noncomputable`** (not executable by `decide` even with Mathlib),
**9 require Mathlib** (absent in the audit environment), **1 anchor-semantic** case.

The shift from parsing (2 %, then 0 %) to execution (15 %, and 100 % on the executable subset) is
the central methodological result of this stand: **reading Lean is unreliable; executing it is
decisive where it is possible at all.**

#### 2.6. Object grounding, not "knownness"

`110 / 548 = 20.07 %` is reported strictly as **Object Grounding**: the Lean definition reproduces
the terms of its target OEIS sequence. All 110 carry a `confirmed` verdict and an `exists` OEIS
state. This is evidence that the formalization is bound to its object. It is **not** evidence of
paraphrase and **not** an assessment of theorem novelty.

#### 2.7. Instrument F3 is demoted to Level 0

F3 acts as a soft `P_D` candidate filter with **no verdict authority**. Empirical basis:

| Observation | Value |
|---|---:|
| Max `para-score` on 8,725 records | **0.799091** |
| Pre-registered `T_para` | **0.9798** |
| Records reaching the threshold | **0** |
| `CONFIRMED_KNOWN` class size | **0** (structurally) |
| E1 inversion: `confirmed → ECHO` | **10.02 %** |
| E1: `known → ECHO` | **4.96 %** |

The threshold was calibrated on a different domain: paraphrase pairs within one text type, whereas
here the measured relation is **task statement (title + docstring) ↔ Mathlib declaration signature**
(`decl_name : signature`), taken from a reference set of 2,000 declarations sampled across the
library. The `CONFIRMED_KNOWN` class is unreachable by construction, and the ranking inverts — open
problems are flagged as echoes more often than known ones. Both are reported as **domain-shift
degradation**, not as evidence about the corpus.

#### 2.8. Coverage Mask — `OUT_OF_SCOPE`

| Support layer | Value | Status |
|---|---:|---|
| `formal-conjectures` ∩ `oeis` | **0** | `OUT_OF_SCOPE` |
| OpenAlex coverage of OEIS records | **1 / 6,462 = 0.02 %** | `OUT_OF_SCOPE` |
| Triangulation at 4/4 agreeing layers | **0** records (max 3/4 = 1 record) | `OUT_OF_SCOPE` |

**Strict formulation.** 4-of-4 = 0 is the *absence of supporting layers beyond the measurement
envelope*, **not** a failure of semantic density. The two families do not intersect at all, and the
bibliographic oracle is effectively blind on OEIS titles. The measurement environment caps
triangulation from above; the object is not at fault.

## Rejected Metrics / Honest Failures & Out-of-Scope Boundaries

### 3.1. Rejected metrics

These were computed and are **deliberately not published as indicators**. They are retained, with
their reasons, because rejecting a metric is itself a result.

| Metric | lefttosolve | Mathlib | Why rejected |
|---|---:|---:|---|
| **Scalar R** `(M1+M3+M5)/3` | 0.98994 | 0.50704 | Inherits the defects of M1 and M5; a scalar manufactures false precision from compromised inputs |
| **M1 concreteness** | 1.00000 | 0.28765 | `abstract = 0` for lefttosolve *by construction* of the dictionary; **11,357 of 11,361** "concrete" entries are the `Oeis` family (an `A`-number prefix is read as a concrete term); 65.06 % of records fall outside the dictionary entirely. The metric measures identifier format, not content. |
| **M5 distance-to-3D-world** | 0.99982 | 0.31546 | Same artefact: 11,361 concrete, `abstract = 2`. Cannot distinguish substantive mathematics from an A-number prefix. |
| **M4 temporal density** | n = 6 | no data | Halted by an HTTP 429 stop line; a distribution over 6 records is not reportable |

The dictionary coverage that undermines M1/M5 is 34.9 % (lefttosolve) vs 29.5 % (Mathlib); the
remaining 65 % is `other` and is **not** silently absorbed into any denominator.

### 3.2. The instrument that could not reach its threshold

Full detail in §2.7. F3 is reported as a failure of the instrument on a new domain: the
pre-registered threshold is unreachable (max 0.799 against 0.9798), the `CONFIRMED_KNOWN` class is
empty by construction, and the ranking inverts between the two strata. No claim is made that the
instrument would have worked had the threshold been lower — that was not tested.

### 3.3. What this audit could not determine

1. **Novelty of `open` results.** Bibliographic oracles are blind on this corpus: OpenAlex resolves
   1 of 6,462 OEIS records (0.02 %). Absence of a hit is **not** evidence of novelty.
2. **Who produced the proofs.** Model names are not verifiable externally; commit traffic arrives
   through CI bots carrying contributor handles.
3. **Batch upload vs. per-submission compilation.** Blocked by `DL4c.1` (403 on logs).
4. **Per-verdict authorship.** Structurally absent from the data.
5. **The true CI coverage ratio.** `DL4c.7`: the API caps run counts, so only a lower bound on
   verified files is available (§2.2).

## Cross-Corpus Comparison

Compact comparison of the three corpora; the math_openai column is summarised from the companion
audit and its files are **not** duplicated here.

| | lefttosolve | math_openai | Mathlib |
|---|---|---|---|
| Volume | 32,519 outcomes | 98,017 formalizations | 680,729 declarations |
| Formal validity | CI compile step with `sorryAx` blocking, on submissions routed through `check-proof.yml` / `batch-check` | **99.998 %** compile (97,484 / 97,486) | reference standard |
| Semantic validity | **undemonstrated** — F3 demoted to Level 0, OpenAlex blind at 0.02 %, kernel 3/3 on executable OEIS | **measured emptiness: 1 / 100** verified fact | — |
| Attribution | **self-declared, unverifiable** | "OpenAI generation" | named humans |
| Connectivity | 0.010 imports / file | — | 3.833 imports / module |
| Age | 9 days | — | 6 years |

**The shared lesson, stated precisely.** In `math_openai`, formal validity coexists with *measured*
semantic emptiness. In `lefttosolve`, formal verification coexists with an *unverifiable provenance layer and
undemonstrated novelty* — its semantic question was not answerable with the instruments available,
which is a different and weaker claim than emptiness. In both cases, compilation certifies typing,
not mathematical reality.

## Reproducibility & Repository Layout

```
README.md                    this file
REPORT.md                    full technical report (English)
PROTOCOL.md                  measurement protocol
prereg/                      pre-registrations (+ REDACTION_NOTE.md where cleaning was needed)
reports/ru/                  original Russian phase reports (protocol primary sources)
data/                        aggregated JSON artefacts behind every number
scripts/                     computation scripts and a standalone number checker
CITATION.cff                 citation metadata
LICENSE                      Apache License 2.0
NOTICE                       attribution
MANIFEST_SHA256.txt          SHA-256 of every file in this repository
.notes/                      manifest and disclosure audit
```

**Standalone check.** `scripts/check_numbers.py` recomputes every figure quoted in this README and
in `REPORT.md` directly from `data/`, with no dependency on any internal workspace:

```bash
python -X utf8 scripts/check_numbers.py          # from the repository root
python -X utf8 scripts/check_numbers.py --root data
```

**Protocol archive.** The remaining scripts (`_l0_*.py` … `_l4c_*.py`) are the computation scripts
as run, kept for auditability. They were executed inside the internal workspace against its
directory tree and are **not** standalone: running them from a fresh clone will fail with missing
input paths. They are shipped as the protocol record, not as a runnable pipeline. Where a script's
inputs were network state (GitHub API responses, OEIS records), the responses are shipped in
`data/` instead, which is what `check_numbers.py` verifies.

**Manifest scope.** `MANIFEST_SHA256.txt` covers every file except itself, hashed as committed with
LF line endings (`.gitattributes` sets `* -text`), so hashes survive a clone on any platform.

## Citation

**DOI: [10.5281/zenodo.24860713](https://doi.org/10.5281/zenodo.24860713)** (concept DOI, always resolves to the latest version).
Versions v1.0.0-v1.0.2 are archived; the latest (v1.0.2) is [10.5281/zenodo.24866266](https://doi.org/10.5281/zenodo.24866266).

## Related Audits & Citation

- **Framework.** Codity v1.0.0 — DOI [10.5281/zenodo.23681953](https://doi.org/10.5281/zenodo.23681953).
- **Companion audit.** [`mif4x4/math-openai-audit`](https://github.com/mif4x4/math-openai-audit) —
  formal vs semantic validity in 751 machine-generated manuscripts.
- **Companion audit (this series).** [`mif4x4/erdos-census-audit`](https://github.com/mif4x4/erdos-census-audit) —
  literature and provenance audit of the Erdős Problems census.

```bibtex
@misc{lefttosolve_audit_2026,
  title  = {Formal Verification Meets Synthetic Attribution: Multi-Layer Audit of the lefttosolve / open-math-agents Platform},
  author = {Dyachkov, Mikhail},
  year   = {2026},
  note   = {Audit conducted under the Codity framework, DOI 10.5281/zenodo.23681953},
  url    = {https://github.com/mif4x4/lefttosolve-audit}
}
```

See [CITATION.cff](CITATION.cff).

## License

Apache License 2.0. See [NOTICE](NOTICE). The platform's source corpus is **not** redistributed;
`data/` contains aggregated audit output only.