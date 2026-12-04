# csl-devanagari

_Created: 02-09-2021 · Last updated: 15-09-2026_

## Why this repo exists

The canonical CDSL source text in [csl-orig](https://github.com/sanskrit-lexicon/csl-orig)
is stored in SLP1 transliteration — compact and unambiguous for machine
processing, but hard for a human proofreader to sanity-check at a glance.
**csl-devanagari mirrors every dictionary's source text into Devanagari script**,
so an editor can visually confirm a correction reads correctly in the native
script, without needing to mentally decode SLP1.

## How it works

1. This repository generates files in which Devanagari script is used instead of SLP1 (as in csl-orig).
2. The data from the csl-orig repository is processed via [to_devanagari.py](https://github.com/sanskrit-lexicon/csl-devanagari/blob/main/scripts/to_devanagari.py) and stored in a `v02/<dict>/<dict>.txt` file in this repository — e.g. [v02/mw/mw.txt](https://github.com/sanskrit-lexicon/csl-devanagari/blob/main/v02/mw/mw.txt).
3. To ensure the conversion is reversible, [to_slp1.py](https://github.com/sanskrit-lexicon/csl-devanagari/blob/main/scripts/to_slp1.py) converts the Devanagari output back to SLP1.
4. After one round-trip through `to_devanagari.py` and `to_slp1.py`, the result is stored in a `slp1/<dict>.txt` file.
5. `slp1/<dict>.txt` is compared with the original [csl-orig/v02/<dict>/<dict>.txt](https://github.com/sanskrit-lexicon/csl-orig/blob/main/v02/mw/mw.txt).
6. The `slp1/` folder is not tracked in this repository — it only holds intermediate files for comparison.
7. If any differences are found, they're written to a `diff/<dict>.txt` file — e.g. [diff/mw.txt](https://github.com/sanskrit-lexicon/csl-devanagari/blob/main/diff/mw.txt).
8. The ideal outcome is that there is no difference between the two files — a clean round-trip proves the Devanagari mirror is faithful to the SLP1 source.

## Usage example

Regenerating the Devanagari mirror for one dictionary:

```bash
cd scripts
bash redo.sh mw
```

This is the real, documented invocation — not re-run live here since it needs
the `indic-transliteration` package and rewrites already-committed tracked
files. What it produces, verified by directly reading the already-committed
output rather than re-running the script:

```
$ wc -l v02/mw/mw.txt
880516 v02/mw/mw.txt
```

`v02/mw/mw.txt` (880,516 lines) is the Devanagari mirror of Monier-Williams'
dictionary, one line per line of the SLP1 source — a proofreader can open this
file directly and read real Devanagari script instead of SLP1 codes.

To regenerate all dictionaries at once:

```bash
cd scripts
bash redo_all.sh
```

`redo_all.sh` first updates the sibling `../../csl-orig` clone. Since 15-09-2026
([#66](https://github.com/sanskrit-lexicon/csl-devanagari/pull/66)) it does so with
`git pull --ff-only origin main` (csl-orig has no `master` branch) and stops if the folder is
missing or the pull fails, instead of converting stale data. Fix the folder or pull csl-orig
by hand, then rerun.

## Dependencies

[indic-transliteration](https://pypi.org/project/indic-transliteration/)

- **Source code** (e.g. `*.py`, `*.php`, `*.js`, `*.sh`) is licensed under the
  **GNU General Public License v3.0** — see [`licenses/GPL-3.0.txt`](licenses/GPL-3.0.txt).
- **Documentation and other original material** are licensed under
  **Creative Commons Attribution-ShareAlike 4.0 International (CC-BY-SA-4.0)** —
  see [`LICENSE`](LICENSE).
- **Dictionary data** (the SLP1 and Devanagari conversions under `slp1/` and
  `v02/`) is **not** licensed by this repository: each dictionary's license,
  attribution and citation terms are stated in its own header file in
  [`csl-orig`](https://github.com/sanskrit-lexicon/csl-orig), at
  `v02/<code>/<code>header.xml`. Those terms vary from dictionary to dictionary
  and may change.
=======

_Dr. Mārcis Gasūns_
