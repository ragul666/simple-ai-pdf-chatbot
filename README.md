# PDF Question Answering (Groq)

This project is a **simple PDF Q&A app** (not RAG).

- It reads PDF files from the `files/` folder
- Extracts text page-by-page
- Sends the full extracted context to Groq LLM
- Answers your questions in terminal

## Not RAG

This project intentionally does **not** use:
- vector database
- embeddings
- chunking/retrieval pipeline

## File Responsibilities

- `main.py`
  - Entry point
  - Loads `GROQ_API_KEY` from env / `.env`
  - Discovers PDFs from `files/` via `get_pdf_files()`
  - Processes PDFs sequentially
  - Runs sample Q&A + interactive loop

- `file_manager.py`
  - `save_file(...)`: validates and writes temp copy to `temp_uploads/`
  - `delete_file(...)`: removes temp file after processing
  - `_validate_pdf(...)`: MIME/header validation

- `document_processor.py`
  - `extract_documents(...)`: extracts text with `PyPDFLoader`
  - `_is_password_protected(...)`: checks encryption
  - Raises clear errors for scanned/no-text PDFs

- `qa_service.py`
  - Initializes Groq model (`ChatGroq`)
  - Builds prompt template
  - `answer_question(...)`: combines extracted pages into context and gets answer

- `requirements.txt`
  - Runtime Python dependencies

- `.env.example`
  - Template for API key config

- `files/`
  - Put your PDFs here

## Setup

1. Create and activate venv

```bash
uv venv
source .venv/bin/activate
```

2. Install dependencies

```bash
uv pip install -r requirements.txt
```

3. Configure env

```bash
cp .env.example .env
# then set GROQ_API_KEY in .env
```

4. Add PDFs to `files/`

5. Run

```bash
python main.py
```

## Notes

- Scanned image-only PDFs are skipped unless they contain selectable text.
- Keep secrets only in `.env` (already gitignored).
# simple-ai-pdf-chatbot
