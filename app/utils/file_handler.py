from pathlib import Path

from app.core.config import settings


ALLOWED_EXTENSIONS = {".pdf", ".png", ".jpg", ".jpeg"}


def validate_file(filename: str, file_size: int):

    extension = Path(filename).suffix.lower()

    if extension not in ALLOWED_EXTENSIONS:
        raise ValueError("Unsupported file format.")

    max_size = settings.MAX_FILE_SIZE_MB * 1024 * 1024

    if file_size > max_size:
        raise ValueError("File exceeds maximum allowed size.")

    if file_size == 0:
        raise ValueError("Uploaded file is empty.")

    return extension