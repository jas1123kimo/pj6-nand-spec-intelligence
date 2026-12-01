# PJ6 Trace Guide

## 1. Entry point
Run python main.py demo. Read main.py first: CLI dispatches to load, extract and compare.

## 2. Document ingestion
nand_spec/documents.py: load() converts page-marked text or PDF text into Chunk(page, text). PDF requires pip install -r requirements.txt. PDF extraction is line-based; arbitrary tables are not supported.

## 3. Retrieval
nand_spec/retrieval.py: tokens() tokenizes words; vector() hashes tokens into 512 dimensions; cosine() measures vector similarity; search() combines BM25-like lexical scoring and cosine scoring. This is reproducible sparse/hash retrieval, not a pretrained semantic embedding model.

## 4. Extraction and validation
nand_spec/extraction.py: extract() retrieves candidate evidence, then scans all lines to avoid missed contradictions. schema.py parse_value() checks command bytes, timing bounds, conditions and units. validate() rejects missing required fields. Each field has value and sources (page, quote).

## 5. Optional AI
With a locally running Ollama server and installed model, run python main.py extract data/micron_demo.txt --model YOUR_LOCAL_MODEL. The LLM proposes source IDs; the deterministic parser still checks every source. This is a guarded candidate-selection demonstration, not general PDF understanding. No external API is used. Do not feed confidential documents to an unapproved model.

## 6. Compare and export
compare() returns changed fields and provenance; use --out to save structured JSON for PJ7. Conditions differ between fixture modes, so values are not necessarily directly comparable in real hardware.

## 7. Tests
python -m unittest discover -s tests -v. Trace missing fields, conflicting sources, unit conversion, invalid command and provenance. GitHub Actions runs tests and exports demo.json.

## Interview
- Why not let an LLM directly generate timing constants? Hallucinations and unit errors can break hardware.
- Why retain source pages? Auditability and review.
- Why full scan after retrieval? Top-k may omit conflicting evidence.
- What is the next step? Map validated metadata to firmware symbols (PJ7), compile/test, then physical validation.
- What is mock versus real? Fixtures and default extraction are synthetic and deterministic. Optional local LLM selects evidence; general neural RAG and vendor PDF tables need further implementation.
