# KNOWLEDGE DOCK — Local Knowledge Assistant

KnowledgeDock searches a folder of text and Markdown notes, retrieves relevant passages, and presents source filenames. Designed for internal FAQs, product docs, policy manuals, and personal knowledge bases.

## Features
- Index a folder of `.txt` and `.md` documents locally.
- Rank passages using TF-IDF-style lexical scoring.
- Return source filenames and matched passages.
- Optional LLM answer grounded only in retrieved evidence, with an insufficient-evidence fallback.

## Run
```bash
python -m unittest discover -s tests -v
python main.py search samples/docs "How do customers reset a password?"
python main.py ask samples/docs "What is the refund window?" --ai
```
Set `AI_API_KEY` for AI answers. Local retrieval works offline. A citation identifies the retrieved file; it does not independently prove the document is current or correct. Python 3.10+.

Author: Anike-Moses Melie Jesse. MIT License.
