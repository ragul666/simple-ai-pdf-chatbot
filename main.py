#!/usr/bin/env python3
"""PDF Q&A System - Reads PDFs from files folder and answers questions using Groq LLM."""

import os
import sys
from pathlib import Path

try:
    from dotenv import load_dotenv
    load_dotenv()
except ImportError:
    pass

from file_manager import FileManager
from document_processor import DocumentProcessor
from qa_service import QAService


def get_pdf_files():
    """Get all PDF files from the files folder."""
    files_dir = Path("files")
    
    if not files_dir.exists():
        print("ERROR: 'files' folder not found.")
        print("Please create a 'files' folder and put your PDFs in it.")
        sys.exit(1)
    
    pdf_files = list(files_dir.glob("*.pdf"))
    if not pdf_files:
        print("ERROR: No PDF files found in the 'files' folder.")
        print("Please add PDF files to the 'files' folder.")
        sys.exit(1)
    
    return sorted(pdf_files)


def main():
    api_key = os.getenv("GROQ_API_KEY")
    if not api_key:
        print("ERROR: GROQ_API_KEY environment variable not set.")
        print("Please set it with: export GROQ_API_KEY='your-api-key-here'")
        sys.exit(1)

    file_manager = FileManager()
    doc_processor = DocumentProcessor()
    
    pdf_files = get_pdf_files()
    print(f"Found {len(pdf_files)} PDF(s) in 'files' folder:")
    for pdf in pdf_files:
        print(f"   - {pdf.name}")
    print()
    
    all_docs = []
    for pdf_path in pdf_files:
        print(f"Processing: {pdf_path.name}")
        with open(pdf_path, "rb") as f:
            uploaded_bytes = f.read()
        saved_path = file_manager.save_file(uploaded_bytes, pdf_path.name)
        try:
            docs = doc_processor.extract_documents(saved_path)
            all_docs.extend(docs)
            print(f"   Extracted {len(docs)} pages")
        except (ValueError, RuntimeError) as e:
            print(f"   Skipped: {e}")
        finally:
            file_manager.delete_file(saved_path)
    
    if not all_docs:
        print("No readable PDF content found. Please check your files.")
        sys.exit(1)
    
    print(f"Total content: {len(all_docs)} pages from {len(pdf_files)} file(s)")
    qa_service = QAService(api_key=api_key)
    
    print("\n" + "="*60)
    print("PDF Q&A System Ready - Ask your questions!")
    print("="*60)
    
    questions = [
        "What is the main summary of this document?",
        "What are the key points discussed?",
        "Are there any important dates or deadlines mentioned?"
    ]
    
    for question in questions:
        print(f"\nQuestion: {question}")
        print("-" * 60)
        answer = qa_service.answer_question(all_docs, question)
        print(f"Answer: {answer}")
    
    print("\n" + "="*60)
    print("Interactive Mode - Type your questions (or 'quit' to exit)")
    print("="*60)
    
    while True:
        user_question = input("\nYour question: ").strip()
        if user_question.lower() in ['quit', 'exit', 'q']:
            print("Goodbye!")
            break
        if not user_question:
            continue
        try:
            answer = qa_service.answer_question(all_docs, user_question)
            print(f"Answer: {answer}")
        except Exception as e:
            print(f"Error: {str(e)}")


if __name__ == "__main__":
    main()
