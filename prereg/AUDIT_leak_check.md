# Disclosure audit (leak check)

This file records a mechanical search of the package for internal identifiers and infrastructure
details, with an item-by-item disposition of every hit.

**Note on this document.** The exact search patterns are held with the internal audit trail and are
deliberately **not** reproduced here — a leak-check file listing the identifiers it checks for
would itself disclose them. Patterns are described by category; hits are quoted and disposed of
individually so the *dispositions* remain verifiable.

**Categories searched:**

| Category | Covers |
|---|---|
| network addresses | private-range IP literals, `host:port` endpoints |
| filesystem paths | internal home directories, local drive letters, mount points, exec temp dirs |
| credentials | API key and its prefix, SSH credential file, passwords, bearer tokens |
| internal component names | internal knowledge-base and service names |
| personal contact | private e-mail addresses other than the author's published address |
| industrial terms | sector vocabulary from unrelated commercial work |

**Result.** All shipped files scanned; **0 genuine leaks** after cleaning.

**Self-reference.** A scan including this file reports more hits than the count above, because this
file names the categories in order to dispose of them. Those hits are the tables themselves.

## 1. Real findings, fixed before delivery

| File | What it was | Action |
|---|---|---|
| `reports/ru/*.md` | internal hosts, home paths, drive letters, an API-key registration address | replaced with `<INTERNAL_HOST>`, `<HOME_DIR>`, `<LOCAL_DRIVE>`, `<REDACTED_EMAIL>` |
| `scripts/*.py` | interpreter paths and a credential-file reference | replaced with placeholders; `py_compile` re-verified on every file |
| `prereg/PREREG_lts2ce3.md`, `PREREG_lts3.md` | internal exec host, home path, embedding endpoint, internal KB name | replaced by placeholders; **both hashes recorded in `REDACTION_NOTE.md`** |
| `data/ci_audit.json` | none (public GitHub run metadata) | retained deliberately — see §3 |
| `notes/manifest.md` (this package) | first draft named the removed tokens | rewritten to describe categories only |

## 2. Categories with zero hits

Confirmed absent from every shipped file: network addresses, credential material, internal
knowledge-base names, industrial vocabulary, private e-mail addresses beyond the author's published
address, local drive letters.

## 3. What is disclosed on purpose

| Disclosed | Why it is safe | Why it is included |
|---|---|---|
| GitHub run ids, actor logins, commit logins | public GitHub API data | they are the CI and authorship evidence |
| Thresholds `T_para = 0.9798`, `T_dup = 0.9882` | pre-registered thresholds | the instrument verdict is unfalsifiable without them |
| Recorded model names from the platform | the platform's own public API output | the provenance finding is exactly about these names |
| OEIS sequence terms and author names | public OEIS data | object grounding cannot be checked without them |
| Normalized similarity scores | measurements | they let a reader re-derive the threshold result |
| Aggregate counts and percentages | the audit's subject matter | this is what is being published |

The line: **the method and its results are public; the infrastructure that produced them is not.**
