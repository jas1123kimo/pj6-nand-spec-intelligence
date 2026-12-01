# PJ6 — NAND Specification Intelligence

Educational NAND firmware specification-to-metadata pipeline for PJ7–PJ10. All included specifications are synthetic, not vendor documentation or safe hardware settings.

## Architecture
PDF or page-marked text → page chunks → hybrid lexical/vector retrieval → evidence-grounded extraction → deterministic validation → JSON metadata and cross-vendor comparison.

## Quick start (Python 3.10+)
```sh
python main.py demo
python main.py extract data/samsung_demo.txt --out output/samsung.json
python main.py search data/micron_demo.txt "tWP minimum timing"
python main.py compare data/samsung_demo.txt data/micron_demo.txt
python -m unittest discover -s tests -v
```
No API key is needed for the offline demo. Optional PDF parsing: pip install -r requirements.txt. See docs/TRACE.md for optional local LLM and code walkthrough.

## Engineering goals
Preserve page and exact evidence, normalize timing units, distinguish min/max, detect missing or contradictory fields, and export structured data for downstream code mapping. Never automatically treat a synthetic specification as a hardware configuration.

## Limitations
The default extractor uses controlled text grammar, and vector retrieval uses hashed token vectors, not neural embeddings. Optional local LLM selects relevant evidence; deterministic validation remains authoritative. Complex tables, scanned PDFs, multiple modes, physical hardware validation and production security require additional work.
