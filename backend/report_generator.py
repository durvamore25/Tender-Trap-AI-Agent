"""PDF analysis report generator using PyMuPDF."""

from datetime import datetime
from typing import Any, Dict, Iterable, List
import pymupdf


def _normalize_list(items: Any) -> List[str]:
    """Convert list-like or string values into a clean list of lines."""
    if items is None:
        return ["None reported."]
    if isinstance(items, str):
        stripped = items.strip()
        return [stripped] if stripped else ["None reported."]
    if isinstance(items, Iterable):
        cleaned = [str(item).strip() for item in items if str(item).strip()]
        return cleaned if cleaned else ["None reported."]
    return [str(items)]


def generate_analysis_report_pdf(
    analysis_result: Dict[str, Any],
    source_filename: str = "tender.pdf",
) -> bytes:
    """Generate a formatted PDF report from AI tender analysis results."""
    if not isinstance(analysis_result, dict) or not analysis_result:
        raise ValueError("analysis_result must be a non-empty dictionary.")

    doc = pymupdf.open()
    page_width, page_height = 595, 842  # A4
    margin_x = 48
    max_width = page_width - 2 * margin_x
    bottom_limit = page_height - 54

    page = doc.new_page(width=page_width, height=page_height)
    y = 48

    def ensure_space(needed: float) -> None:
        nonlocal page, y
        if y + needed > bottom_limit:
            page = doc.new_page(width=page_width, height=page_height)
            y = 48

    def write_wrapped(text: str, fontsize: float = 10.5, color=(0.06, 0.09, 0.16), bold: bool = False) -> None:
        nonlocal y
        fontname = "helv" if not bold else "hebo"
        line_height = fontsize * 1.45
        words = text.split()
        if not words:
            y += line_height * 0.5
            return

        current_line = ""
        for word in words:
            candidate = f"{current_line} {word}".strip()
            if pymupdf.get_text_length(candidate, fontname=fontname, fontsize=fontsize) <= max_width:
                current_line = candidate
            else:
                ensure_space(line_height)
                page.insert_text((margin_x, y), current_line, fontname=fontname, fontsize=fontsize, color=color)
                y += line_height
                current_line = word

        if current_line:
            ensure_space(line_height)
            page.insert_text((margin_x, y), current_line, fontname=fontname, fontsize=fontsize, color=color)
            y += line_height

    def write_section(title: str, body_lines: List[str], bullet: bool = False) -> None:
        nonlocal y
        ensure_space(36)
        y += 8
        page.insert_text((margin_x, y), title, fontname="hebo", fontsize=12.5, color=(0.12, 0.23, 0.54))
        y += 6
        page.draw_line((margin_x, y), (page_width - margin_x, y), color=(0.85, 0.90, 0.98), width=1)
        y += 14
        for line in body_lines:
            prefix = "• " if bullet else ""
            write_wrapped(f"{prefix}{line}", fontsize=10.2)
            y += 2

    # Header banner
    header_rect = pymupdf.Rect(margin_x, y, page_width - margin_x, y + 66)
    page.draw_rect(header_rect, color=None, fill=(0.12, 0.23, 0.54))
    page.insert_text((margin_x + 16, y + 26), "Tender Trap - AI Analysis Report", fontname="hebo", fontsize=16, color=(1, 1, 1))
    meta_line = f"Source: {source_filename}   |   Generated: {datetime.now().strftime('%Y-%m-%d %H:%M')}"
    page.insert_text((margin_x + 16, y + 48), meta_line, fontname="helv", fontsize=9.5, color=(0.86, 0.92, 1))
    y += 84

    summary_val = analysis_result.get("tender_summary") or analysis_result.get("summary") or "Not provided."
    eligibility_val = analysis_result.get("eligibility") or analysis_result.get("eligibility_analysis") or "Not provided."
    required_docs = _normalize_list(analysis_result.get("required_documents"))
    missing_docs = _normalize_list(analysis_result.get("missing_documents"))
    risks = _normalize_list(analysis_result.get("disqualification_risks") or analysis_result.get("risks"))
    recommendation = analysis_result.get("recommendation") or analysis_result.get("final_recommendation") or "Needs Manual Review"

    write_section("1. Tender Summary", _normalize_list(summary_val), bullet=False)
    write_section("2. Eligibility Analysis", _normalize_list(eligibility_val), bullet=False)
    write_section("3. Required Documents", required_docs, bullet=True)
    write_section("4. Missing Documents", missing_docs, bullet=True)
    write_section("5. Disqualification Risks", risks, bullet=True)
    write_section("6. Final Recommendation", _normalize_list(recommendation), bullet=False)

    pdf_bytes = doc.tobytes()
    doc.close()
    return pdf_bytes
