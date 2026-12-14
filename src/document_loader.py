
from io import BytesIO
from pathlib import Path
import shutil

import pymupdf
import pytesseract
from PIL import Image


# Find Tesseract automatically (Windows and Linux)
tesseract_path = shutil.which("tesseract")

if tesseract_path:
    pytesseract.pytesseract.tesseract_cmd = tesseract_path

else:
    windows_path = Path(
        r"C:\Program Files\Tesseract-OCR\tesseract.exe"
    )

    if windows_path.exists():
        pytesseract.pytesseract.tesseract_cmd = str(windows_path)


def load_document(uploaded_file):
    """Extract text from PDF and image files."""

    file_name = uploaded_file.name
    file_bytes = uploaded_file.getvalue()
    extension = Path(file_name).suffix.lower()

    documents = []

    if extension == ".pdf":

        pdf = pymupdf.open(stream=file_bytes, filetype="pdf")

        for page_number, page in enumerate(pdf, start=1):

            text = page.get_text("text").strip()

            # Use OCR if the PDF page has no selectable text
            if not text:
                pix = page.get_pixmap(dpi=200)
                image = Image.open(
                    BytesIO(pix.tobytes("png"))
                )
                text = pytesseract.image_to_string(image).strip()

            if text:
                documents.append({
                    "text": text,
                    "source": file_name,
                    "page": page_number
                })

        pdf.close()

    elif extension in [".jpg", ".jpeg", ".png"]:

        image = Image.open(BytesIO(file_bytes))
        text = pytesseract.image_to_string(image).strip()

        if text:
            documents.append({
                "text": text,
                "source": file_name,
                "page": 1
            })

    else:
        raise ValueError("Unsupported file format.")

    return documents
