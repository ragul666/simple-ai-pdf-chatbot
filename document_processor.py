from typing import List
from langchain_community.document_loaders import PyPDFLoader
from langchain_core.documents import Document
from pypdf import PdfReader
from pypdf.errors import PdfReadError

class DocumentProcessor:
    def extract_documents(self, file_path: str) -> List[Document]:
        try:
            print(f"Loading PDF from: {file_path}...")
            
            if self._is_password_protected(file_path):
                raise ValueError("PDF is password protected. Please provide an unlocked version.")
            
            loader = PyPDFLoader(file_path)
            documents = loader.load()
            
            if not documents or all(len(doc.page_content.strip()) == 0 for doc in documents):
                print("\n  WARNING: This PDF appears to be scanned/image-based with no text layer.")
                print("The system cannot extract text from image-based PDFs.")
                print("\nTo use this PDF, you need to:")
                print("  1. Convert it to a text-based PDF using OCR software")
                print("  2. Or use a different PDF that contains selectable text")
                raise ValueError("No text content found in PDF. Please provide a PDF with text layer.")
            
            print(f"Extracted {len(documents)} pages.")
            return documents
            
        except PdfReadError as e:
            raise ValueError(f"Failed to read PDF: {str(e)}. File may be corrupted or encrypted.")
        except ValueError:
            raise
        except Exception as e:
            raise RuntimeError(f"Unexpected error during document extraction: {str(e)}")

    def _is_password_protected(self, file_path: str) -> bool:
        try:
            reader = PdfReader(file_path)
            return reader.is_encrypted
        except Exception:
            return False

