# Tender Trap – AI Government Tender Investigator

A Streamlit-based SaaS dashboard for uploading government tender PDFs, extracting document text, surfacing disqualification risks, checking vendor eligibility, and exporting PDF analysis reports.

## Features

- **Home Dashboard**: Overview KPI cards, Recent Activity feed, and Quick Actions (`Upload Tender`, `Check Eligibility`).
- **Tender Analysis**: PDF upload (`st.file_uploader`) with file metadata display, PyMuPDF text extraction, handling for invalid/corrupted/scanned PDFs, expandable extracted-text viewer, and **Analyze Tender** trigger.
- **PDF Report Export**: Generates a downloadable A4 PDF analysis report (`Download Analysis Report`) containing Tender Summary, Eligibility Analysis, Required Documents, Missing Documents, Disqualification Risks, and Final Recommendation.
- **Eligibility Check**: Dedicated workspace connected to `backend/eligibility.py`.

## Project Structure

```text
Tender-Trap/
├── app.py
├── requirements.txt
├── README.md
├── .gitignore
├── backend/
│   ├── __init__.py
│   ├── analysis.py
│   ├── eligibility.py
│   ├── pdf_extractor.py
│   └── report_generator.py
└── frontend/
    ├── __init__.py
    └── style.py
```

## Local Setup

```bash
python -m venv .venv
# Windows PowerShell:
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
streamlit run app.py
```
