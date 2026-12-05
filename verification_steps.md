# Verification steps — how to reproduce every number

Conventions: thresholds and stop lines were pre-registered. Python 3.10+ standard library is
sufficient for every check except kernel execution (Lean 4.34.1, §7).

## 1. Outcomes — 32,519

```python
import json
d = json.load(open('data/l0_analysis.json'))
print(d['parse']['total'])        # 32519
print(d['parse']['unparsed'])     # 0
```

**Acceptance:** `total == 32519` and `unparsed == 0`.

## 2. CI coverage — ≈ 6,788 vs 32,519 (79.1 %)

```python
import json
t = json.load(open('data/ci_throughput.json'))['throughput']
print(t['check_proof_window_count'])   # 2500
print(t['batch_runs_window'])          # 67
print(t['avg_files_per_batch_run'])    # 64.0
print(t['ci_verified_files_est'])      # 6788
print(t['uncovered_share_est'])        # 0.7913
```

**Acceptance:** `ci_verified_files_est == 2500 + 67*64` (rounded) and
`uncovered_share_est == (32519 - est)/32519` to 4 dp.

## 3. Outcome structure — 68.6 % / 41.7 %

```python
import json
p = json.load(open('data/passport_v2.json'))['profiles']['P_M']['completed_vs_incomplete']
print(p['reduction_share'])    # 0.4169
print(p['incomplete_share'])   # 0.6859
```

**Acceptance:** `(13557+6940+1804)/32519` equals `incomplete_share` to 4 dp.

## 4. Review independence — 89/100

```python
import json
r = json.load(open('data/review_independence.json'))
print(r['author_in_records_present'])   # False
print(r['file_commit_authors'])         # {'claude': 89, 'Guillaume B': 9, 'Guillaume BAUD': 2}
print(r['org_public_members'])          # []
```

**Acceptance:** `author_in_records_present is False` and `claude` share = 0.89.

## 5. Off-diagonal — 66

```python
import json
o = json.load(open('data/offdiag_66.json'))
print(o['n_offdiag'])   # 66
print(o['cells'])       # 4 cells summing to 66
```

**Acceptance:** `n_offdiag == len(o['records']) == sum(o['cells'].values()) == 66`.

## 6. M2 — 0.010 vs 3.833

```python
import json
m = json.load(open('data/m2_connectivity.json'))
print(m['mean_imports_per_module'])   # 3.833
print(m['n_unique_modules'])          # 4922
```

**Acceptance:** `3.833 / 0.010` ≈ 383 (integer part 383).

## 7. Kernel execution — 3/3 on a correct anchor

```python
import json
e = json.load(open('data/exec_stats.json'))
print(e['n_proved'], e['n_pilot'])     # 3 20
print(e['M3_2_classes'])
```

**Acceptance:** `n_proved == 3`; the three ids are `oeis-a071284`, `oeis-a071286`, `oeis-a071288`.
Re-execution requires Lean 4.34.1 and the relevant statement files; Mathlib is not required for
these three.

## 8. Instrument F3 — unreachable threshold

```python
import json
p = json.load(open('data/passport_v2.json'))['profiles']['P_M']['F3_instrument_status']
print(p['max_para_score'], p['para_threshold'], p['confirmed_known_class'])
```

**Acceptance:** `0.799091 < 0.9798` and `confirmed_known_class == 0`.

## 9. Coverage Mask

```python
import json
c = json.load(open('data/passport_v2.json'))['profiles']['P_M']['coverage_mask']
print(c['fc_intersect_oeis'])    # 0
print(c['openalex_oeis_found'])  # 1
print(c['openalex_oeis_denominator'])  # 6462
```

**Acceptance:** `fc_intersect_oeis == 0` and `1/6462 ≈ 0.0002`.

## 10. Integrity

```bash
sha256sum -c MANIFEST_SHA256.txt
```

**Acceptance:** all OK. Cleaned pre-registrations carry both hashes in
`prereg/REDACTION_NOTE.md`.
