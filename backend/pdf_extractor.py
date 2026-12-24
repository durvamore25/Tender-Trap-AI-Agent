"""PDF text extraction utilities using PyMuPDF."""

from typing import Any, Dict
import pymupdf


def extract_text_from_pdf(file_bytes: bytes, filename: str = "") -> Dict[str, Any]:
    """Extract text from PDF bytes and handle invalid, corrupted, or scanned PDFs."""
    if not file_bytes:
        return {
            "success": False,
            "error_type": "invalid",
            "message": "The uploaded file is empty.",
            "text": "",
            "page_count": 0,
            "char_count": 0,
        }

    if filename and not filename.lower().endswith(".pdf"):
        return {
            "success": False,
            "error_type": "invalid",
            "message": "Invalid file format. Please upload a valid PDF (.pdf) file.",
            "text": "",
            "page_count": 0,
            "char_count": 0,
        }

    if not file_bytes.lstrip().startswith(b"%PDF"):
        return {
            "success": False,
            "error_type": "invalid",
            "message": "The uploaded file does not appear to be a valid PDF document.",
            "text": "",
            "page_count": 0,
            "char_count": 0,
        }

    try:
        with pymupdf.open(stream=file_bytes, filetype="pdf") as doc:
            if doc.is_encrypted:
                return {
                    "success": False,
                    "error_type": "encrypted",
                    "message": "This PDF is password-protected. Please upload an unlocked PDF.",
                    "text": "",
                    "page_count": doc.page_count,
                    "char_count": 0,
                }

            if doc.page_count == 0:
                return {
                    "success": False,
                    "error_type": "corrupted",
                    "message": "This PDF contains no pages and may be corrupted.",
                    "text": "",
                    "page_count": 0,
                    "char_count": 0,
                }

            pages_text = []
            for idx, page in enumerate(doc, start=1):
                page_text = page.get_text("text").strip()
                if page_text:
                    pages_text.append(f"--- Page {idx} ---\n{page_text}")

            full_text = "\n\n".join(pages_text).strip()
            if not full_text:
                return {
                    "success": False,
                    "error_type": "scanned",
                    "message": (
                        "No selectable text was found in this PDF. It appears to be a scanned "
                        "or image-based document."
                    ),
                    "text": "",
                    "page_count": doc.page_count,
                    "char_count": 0,
                }

            return {
                "success": True,
                "error_type": None,
                "message": "PDF text extracted successfully.",
                "text": full_text,
                "page_count": doc.page_count,
                "char_count": len(full_text),
            }

    except Exception:
        return {
            "success": False,
            "error_type": "corrupted",
            "message": "Unable to read this PDF. The file may be corrupted or malformed.",
            "text": "",
            "page_count": 0,
            "char_count": 0,
        }
