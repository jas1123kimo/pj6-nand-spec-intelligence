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
No API key is needed for the offline demo. Optional PDF parsing: pip install -r requirements.txt. For OpenAI-assisted extraction, install the dependencies, set `OPENAI_API_KEY` in your environment, and select a model:

```sh
python -m pip install -r requirements.txt
python main.py extract data/micron_demo.txt --model gpt-4.1-mini --out output/micron.json
```

The OpenAI Responses API receives the numbered document lines, page numbers and requested field names. It returns candidate line IDs. Python parses values from the original lines and checks for conflicts. See [the trace guide](docs/TRACE.md) for the full path.

## Limitations
The default extractor uses controlled text grammar, and vector retrieval uses hashed token vectors, not neural embeddings. In OpenAI mode the model selects evidence and Python validates each field. Complex tables, scanned PDFs, multiple modes, physical hardware validation and production security require additional work.
