import os

try:
    import magic
    MAGIC_AVAILABLE = True
except ImportError:
    MAGIC_AVAILABLE = False

class FileManager:
    def __init__(self, upload_dir="./temp_uploads"):
        self.upload_dir = upload_dir
        os.makedirs(self.upload_dir, exist_ok=True)

    def save_file(self, uploaded_file_bytes: bytes, filename: str) -> str:
        if not self._validate_pdf(uploaded_file_bytes):
            raise ValueError("Invalid PDF file. File may be corrupted or not a valid PDF.")
        
        file_path = os.path.join(self.upload_dir, filename)
        with open(file_path, "wb") as f:
            f.write(uploaded_file_bytes)
        return file_path

    def delete_file(self, file_path: str) -> None:
        if os.path.exists(file_path):
            os.remove(file_path)
            print(f"Cleaned up: {file_path}")

    def _validate_pdf(self, file_bytes: bytes) -> bool:
        if MAGIC_AVAILABLE:
            try:
                mime = magic.from_buffer(file_bytes, mime=True)
                return mime == 'application/pdf'
            except Exception as e:
                print(f"MIME validation failed: {e}. Using fallback validation.")
        
        return file_bytes.startswith(b'%PDF')
