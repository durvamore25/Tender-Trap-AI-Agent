"""Streamlit entry point for Tender Trap – AI Government Tender Investigator."""

import html
from pathlib import Path
import sys

import streamlit as st

PROJECT_ROOT = Path(__file__).resolve().parent
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from backend.analysis import get_placeholder_summary
from backend.eligibility import check_eligibility_stub
from backend.pdf_extractor import extract_text_from_pdf
from backend.report_generator import generate_analysis_report_pdf
from frontend.style import apply_styles

NAV_OPTIONS = ["Home", "Tender Analysis", "Eligibility Check"]


def _format_file_size(num_bytes: int) -> str:
    """Format byte count into a human-readable string."""
    if num_bytes < 1024:
        return f"{num_bytes} B"
    if num_bytes < 1024 * 1024:
        return f"{num_bytes / 1024:.1f} KB"
    return f"{num_bytes / (1024 * 1024):.2f} MB"


def _navigate_to(page_name: str) -> None:
    """Update active page in session state and rerun."""
    st.session_state["nav_page"] = page_name
    st.rerun()


def _render_metric_card(label: str, value: object, icon: str, hint: str) -> None:
    """Render a styled blue-and-white KPI metric card."""
    st.markdown(
        f"""
        <div class="tt-card">
            <div class="tt-card-top">
                <span class="tt-card-label">{label}</span>
                <span class="tt-card-icon">{icon}</span>
            </div>
            <div class="tt-card-value">{value}</div>
            <div class="tt-card-hint">{hint}</div>
        </div>
        """,
        unsafe_allow_html=True,
    )


def _render_home() -> None:
    """Render the Home dashboard view."""
    summary = get_placeholder_summary()
    tenders_scanned = summary.get("tenders_scanned", 0)
    eligible_tenders = summary.get("eligible_tenders", 0)
    risk_flags = summary.get("risk_flags", 0)
    avg_match_score = summary.get("avg_match_score", "—")

    # Welcome Section
    st.markdown(
        """
        <div class="tt-hero">
            <div class="tt-hero-badge">AI Government Tender Investigator</div>
            <h1>Welcome to Tender Trap</h1>
            <p>
                Screen government tender documents for hidden compliance traps, high-risk clauses,
                and vendor eligibility gaps before committing resources to a bid.
            </p>
        </div>
        """,
        unsafe_allow_html=True,
    )

    # Metric Cards
    col1, col2, col3, col4 = st.columns(4)
    with col1:
        _render_metric_card(
            "Tenders Scanned",
            tenders_scanned,
            "📄",
            "Documents analyzed this session",
        )
    with col2:
        _render_metric_card(
            "Eligible Tenders",
            eligible_tenders,
            "✅",
            "Passing vendor criteria",
        )
    with col3:
        _render_metric_card(
            "Risk Flags",
            risk_flags,
            "⚠️",
            "Clauses requiring review",
        )
    with col4:
        _render_metric_card(
            "Average Match Score",
            avg_match_score,
            "🎯",
            "Awaiting tender evaluation",
        )

    st.markdown("<div style='height: 1.25rem;'></div>", unsafe_allow_html=True)

    # Main 2-column dashboard section: Recent Activity + Quick Actions
    left_col, right_col = st.columns([1.45, 1], gap="large")

    with left_col:
        st.markdown(
            """
            <div class="tt-panel">
                <div class="tt-panel-title">Recent Activity</div>
                <p class="tt-panel-sub">Live log of tender scans and eligibility checks</p>
                <div class="tt-empty-state">
                    <strong>No recent tender activity yet</strong>
                    <p>
                        Upload a tender document or run an eligibility check using Quick Actions
                        to populate your investigation feed.
                    </p>
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )

    with right_col:
        st.markdown(
            """
            <div class="tt-panel">
                <div class="tt-panel-title">Quick Actions</div>
                <p class="tt-panel-sub">Jump directly into your core workflows</p>
                <div class="tt-action-card">
                    <strong>1. Analyze a Tender PDF</strong>
                    <p>Scan RFP clauses for hidden penalties, tight deadlines, and compliance traps.</p>
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )
        if st.button("Upload Tender", type="primary", use_container_width=True):
            _navigate_to("Tender Analysis")

        st.markdown(
            """
            <div class="tt-action-card" style="margin-top: 0.9rem;">
                <strong>2. Verify Vendor Eligibility</strong>
                <p>Compare your company profile against mandatory qualification requirements.</p>
            </div>
            """,
            unsafe_allow_html=True,
        )
        if st.button("Check Eligibility", type="secondary", use_container_width=True):
            _navigate_to("Eligibility Check")


def main() -> None:
    st.set_page_config(
        page_title="Tender Trap | AI Government Tender Investigator",
        page_icon="🛡️",
        layout="wide",
    )
    apply_styles()

    if "nav_page" not in st.session_state:
        st.session_state["nav_page"] = "Home"

    with st.sidebar:
        st.markdown(
            """
            <div class="tt-sidebar-brand">
                <div class="tt-sidebar-logo">🛡️</div>
                <div>
                    <div class="tt-sidebar-title">Tender Trap</div>
                    <div class="tt-sidebar-sub">AI Tender Investigator</div>
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )
        st.divider()
        st.markdown('<div class="tt-nav-label">Workspace</div>', unsafe_allow_html=True)
        page = st.radio(
            "Navigation",
            NAV_OPTIONS,
            key="nav_page",
            label_visibility="collapsed",
        )
        st.divider()
        st.markdown(
            """
            <div class="tt-sidebar-status">
                <div><span class="tt-status-dot"></span><strong>System Ready</strong></div>
                <div style="margin-top: 0.3rem;">Frontend active. Backend modules connected as stubs.</div>
            </div>
            """,
            unsafe_allow_html=True,
        )

    if page == "Home":
        _render_home()

    elif page == "Tender Analysis":
        st.markdown(
            """
            <div class="tt-hero">
                <div class="tt-hero-badge">Module · Risk Detection</div>
                <h1>Tender Analysis</h1>
                <p>Upload a government tender PDF to extract its text and prepare it for AI clause-risk analysis.</p>
            </div>
            """,
            unsafe_allow_html=True,
        )

        st.markdown(
            """
            <div class="tt-panel">
                <div class="tt-panel-title">Upload Tender Document</div>
                <p class="tt-panel-sub">Accepted format: PDF (.pdf)</p>
            </div>
            """,
            unsafe_allow_html=True,
        )

        uploaded_file = st.file_uploader(
            "Choose a tender PDF file",
            type=["pdf"],
            accept_multiple_files=False,
            help="Only PDF documents are supported.",
        )

        if uploaded_file is not None:
            file_bytes = uploaded_file.getvalue()
            file_size_str = _format_file_size(len(file_bytes))

            st.markdown(
                f"""
                <div class="tt-file-meta">
                    <div class="tt-file-meta-item">
                        <span>Uploaded File</span>
                        <strong>{html.escape(uploaded_file.name)}</strong>
                    </div>
                    <div class="tt-file-meta-item">
                        <span>File Size</span>
                        <strong>{file_size_str}</strong>
                    </div>
                </div>
                """,
                unsafe_allow_html=True,
            )

            extraction = extract_text_from_pdf(file_bytes, uploaded_file.name)

            if not extraction["success"]:
                if extraction["error_type"] == "scanned":
                    st.warning(extraction["message"])
                else:
                    st.error(extraction["message"])
            else:
                st.success(
                    f"Extracted {extraction['char_count']:,} characters across "
                    f"{extraction['page_count']} page(s)."
                )

                with st.expander("View Extracted PDF Text", expanded=False):
                    st.text_area(
                        "Extracted Text",
                        value=extraction["text"],
                        height=320,
                        disabled=True,
                        label_visibility="collapsed",
                    )

                st.markdown("<div style='height: 0.5rem;'></div>", unsafe_allow_html=True)
                btn_col1, btn_col2 = st.columns([1, 1])
                with btn_col1:
                    if st.button("Analyze Tender", type="primary", use_container_width=True):
                        analysis_summary = get_placeholder_summary()
                        st.info(
                            f"Connected to backend/analysis.py (status: {analysis_summary['status']}). "
                            "Extracted text is ready for full AI clause-risk analysis."
                        )

                analysis_result = st.session_state.get("analysis_result")
                with btn_col2:
                    if isinstance(analysis_result, dict) and analysis_result:
                        report_bytes = generate_analysis_report_pdf(
                            analysis_result,
                            source_filename=uploaded_file.name,
                        )
                        report_name = f"{uploaded_file.name.rsplit('.', 1)[0]}_analysis_report.pdf"
                        st.download_button(
                            "Download Analysis Report",
                            data=report_bytes,
                            file_name=report_name,
                            mime="application/pdf",
                            type="secondary",
                            use_container_width=True,
                        )
                    else:
                        st.button(
                            "Download Analysis Report",
                            disabled=True,
                            use_container_width=True,
                            help="Run AI tender analysis first to generate a downloadable PDF report.",
                        )

    elif page == "Eligibility Check":
        stub = check_eligibility_stub()
        st.markdown(
            """
            <div class="tt-hero">
                <div class="tt-hero-badge">Module · Qualification</div>
                <h1>Eligibility Check</h1>
                <p>Evaluate vendor qualifications against mandatory government tender requirements.</p>
            </div>
            """,
            unsafe_allow_html=True,
        )
        st.markdown(
            f"""
            <div class="tt-panel">
                <div class="tt-panel-title">Eligibility Workspace</div>
                <p class="tt-panel-sub">Connected to <code>backend/eligibility.py</code></p>
                <div class="tt-empty-state">
                    <strong>Eligibility Engine Status</strong>
                    <p>{stub['message']}</p>
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )


if __name__ == "__main__":
    main()
