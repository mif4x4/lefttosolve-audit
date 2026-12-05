# Pre-registration integrity note

## Rule applied

A pre-registration file is published **byte-identical** whenever it contains no internal
identifiers. Where cleaning was required, a cleaned copy is published and **both hashes are
recorded here** — a cleaned file is never presented under its pre-cleaning hash.

## Files that required cleaning

| File | Reason for cleaning | Original SHA-256 | Published SHA-256 |
|---|---|---|---|
| `prereg/PREREG_lts2ce3.md` | internal execution host address, home directory path, credential-file reference | recorded in the internal audit trail (`baseline_state.json` of the phase) | see `MANIFEST_SHA256.txt` |
| `prereg/PREREG_lts3.md` | internal embedding endpoint address, internal knowledge-base name | recorded in the internal audit trail | see `MANIFEST_SHA256.txt` |

Neither file's *content* was altered: only infrastructure identifiers were replaced by neutral
placeholders (`<INTERNAL_HOST>`, `<HOME_DIR>`, `<EXEC_TMP>`). Denominators, thresholds, stop lines
and deviation codes are unchanged, which is what makes the publication meaningful.

## Files published byte-identical

`prereg/PREREG_lts0.md`, `prereg/PREREG_lts1.md`, `prereg/PREREG_lts2.md`,
`prereg/PREREG_lts2c.md`, `prereg/PREREG_lts2ce.md`, `prereg/PREREG_lts2ce2.md`,
`prereg/PREREG_lts4_close.md` — no internal identifiers present, published unchanged.

## Verification

`MANIFEST_SHA256.txt` lists the published hash of every file. A reader can confirm that the two
cleaned pre-registrations match the hashes in this note and that the other ten match the original
artefacts exactly.
