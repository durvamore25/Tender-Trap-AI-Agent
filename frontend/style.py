"""Blue-and-white SaaS dashboard styling for Tender Trap."""

import streamlit as st


def apply_styles() -> None:
    """Inject custom CSS for a polished blue-and-white AI SaaS Streamlit dashboard."""
    st.markdown(
        """
        <style>
            /* Global canvas */
            .stApp {
                background: radial-gradient(circle at top right, #eff6ff 0%, #f8fafc 45%, #f1f5f9 100%);
                color: #0f172a;
            }
            .block-container {
                padding-top: 1.75rem;
                padding-bottom: 2.5rem;
                max-width: 1200px;
            }

            /* Sidebar */
            [data-testid="stSidebar"] {
                background-color: #ffffff;
                border-right: 1px solid #e2e8f0;
            }
            [data-testid="stSidebar"] > div:first-child {
                padding-top: 1.5rem;
                padding-left: 1rem;
                padding-right: 1rem;
            }
            .tt-sidebar-brand {
                display: flex;
                align-items: center;
                gap: 0.7rem;
                padding: 0.4rem 0.25rem 0.75rem 0.25rem;
            }
            .tt-sidebar-logo {
                width: 38px;
                height: 38px;
                border-radius: 10px;
                background: linear-gradient(135deg, #1e3a8a 0%, #2563eb 100%);
                color: #ffffff;
                display: flex;
                align-items: center;
                justify-content: center;
                font-size: 1.15rem;
                box-shadow: 0 4px 12px rgba(37, 99, 235, 0.25);
                flex-shrink: 0;
            }
            .tt-sidebar-title {
                font-size: 1.1rem;
                font-weight: 700;
                color: #0f172a;
                line-height: 1.2;
            }
            .tt-sidebar-sub {
                font-size: 0.75rem;
                color: #64748b;
            }
            .tt-nav-label {
                font-size: 0.72rem;
                font-weight: 700;
                text-transform: uppercase;
                letter-spacing: 0.08em;
                color: #94a3b8;
                margin: 0.75rem 0 0.35rem 0.25rem;
            }
            [data-testid="stSidebar"] div[role="radiogroup"] > label {
                padding: 0.55rem 0.75rem;
                border-radius: 10px;
                margin-bottom: 0.25rem;
                border: 1px solid transparent;
                transition: all 0.15s ease;
            }
            [data-testid="stSidebar"] div[role="radiogroup"] > label:hover {
                background-color: #f1f5f9;
            }
            .tt-sidebar-status {
                background: #f8fafc;
                border: 1px solid #e2e8f0;
                border-radius: 12px;
                padding: 0.85rem 0.95rem;
                margin-top: 1rem;
                font-size: 0.82rem;
                color: #475569;
            }
            .tt-status-dot {
                display: inline-block;
                width: 8px;
                height: 8px;
                border-radius: 999px;
                background-color: #2563eb;
                margin-right: 6px;
            }

            /* Welcome Hero */
            .tt-hero {
                background: linear-gradient(135deg, #1e3a8a 0%, #1d4ed8 55%, #2563eb 100%);
                color: #ffffff;
                padding: 2rem 2.25rem;
                border-radius: 16px;
                margin-bottom: 1.5rem;
                box-shadow: 0 12px 28px rgba(30, 58, 138, 0.16);
                position: relative;
                overflow: hidden;
            }
            .tt-hero-badge {
                display: inline-block;
                background: rgba(255, 255, 255, 0.16);
                border: 1px solid rgba(255, 255, 255, 0.28);
                color: #eff6ff;
                font-size: 0.75rem;
                font-weight: 600;
                letter-spacing: 0.04em;
                text-transform: uppercase;
                padding: 0.28rem 0.75rem;
                border-radius: 999px;
                margin-bottom: 0.85rem;
            }
            .tt-hero h1 {
                margin: 0 0 0.45rem 0;
                font-size: 1.95rem;
                font-weight: 700;
                letter-spacing: -0.02em;
                color: #ffffff;
            }
            .tt-hero p {
                margin: 0;
                font-size: 1rem;
                line-height: 1.55;
                color: #dbeafe;
                max-width: 720px;
            }

            /* KPI Metric Cards */
            .tt-card {
                background-color: #ffffff;
                border: 1px solid #e2e8f0;
                border-top: 3px solid #2563eb;
                border-radius: 14px;
                padding: 1.2rem 1.3rem;
                box-shadow: 0 4px 14px rgba(15, 23, 42, 0.04);
                transition: transform 0.18s ease, box-shadow 0.18s ease;
                height: 100%;
            }
            .tt-card:hover {
                transform: translateY(-2px);
                box-shadow: 0 10px 24px rgba(37, 99, 235, 0.1);
            }
            .tt-card-top {
                display: flex;
                align-items: center;
                justify-content: space-between;
                margin-bottom: 0.65rem;
            }
            .tt-card-label {
                font-size: 0.78rem;
                font-weight: 700;
                text-transform: uppercase;
                letter-spacing: 0.05em;
                color: #64748b;
            }
            .tt-card-icon {
                width: 32px;
                height: 32px;
                border-radius: 9px;
                background-color: #eff6ff;
                color: #1d4ed8;
                display: flex;
                align-items: center;
                justify-content: center;
                font-size: 0.95rem;
            }
            .tt-card-value {
                font-size: 1.8rem;
                font-weight: 700;
                color: #0f172a;
                letter-spacing: -0.02em;
                line-height: 1.15;
                margin-bottom: 0.3rem;
            }
            .tt-card-hint {
                font-size: 0.78rem;
                color: #64748b;
            }

            /* Content Panels */
            .tt-panel {
                background-color: #ffffff;
                border: 1px solid #e2e8f0;
                border-radius: 14px;
                padding: 1.35rem 1.5rem;
                box-shadow: 0 4px 14px rgba(15, 23, 42, 0.04);
                margin-bottom: 1rem;
            }
            .tt-panel-title {
                font-size: 1.05rem;
                font-weight: 700;
                color: #1e3a8a;
                margin: 0 0 0.25rem 0;
            }
            .tt-panel-sub {
                font-size: 0.85rem;
                color: #64748b;
                margin: 0 0 1rem 0;
            }
            .tt-empty-state {
                background-color: #f8fafc;
                border: 1px dashed #cbd5e1;
                border-radius: 12px;
                padding: 1.5rem 1.25rem;
                text-align: center;
                color: #475569;
            }
            .tt-empty-state strong {
                display: block;
                color: #1e3a8a;
                margin-bottom: 0.3rem;
                font-size: 0.95rem;
            }
            .tt-empty-state p {
                margin: 0;
                font-size: 0.85rem;
                color: #64748b;
            }
            .tt-action-card {
                background-color: #f8fafc;
                border: 1px solid #e2e8f0;
                border-radius: 12px;
                padding: 1rem 1.1rem;
                margin-bottom: 0.75rem;
            }
            .tt-action-card strong {
                display: block;
                color: #0f172a;
                font-size: 0.92rem;
                margin-bottom: 0.2rem;
            }
            .tt-action-card p {
                margin: 0;
                font-size: 0.82rem;
                color: #64748b;
            }
            .tt-file-meta {
                display: flex;
                flex-wrap: wrap;
                gap: 1.5rem;
                background-color: #f8fafc;
                border: 1px solid #dbeafe;
                border-left: 4px solid #2563eb;
                border-radius: 10px;
                padding: 0.9rem 1.15rem;
                margin: 0.85rem 0 1rem 0;
            }
            .tt-file-meta-item span {
                display: block;
                font-size: 0.72rem;
                font-weight: 700;
                text-transform: uppercase;
                letter-spacing: 0.05em;
                color: #64748b;
            }
            .tt-file-meta-item strong {
                font-size: 0.95rem;
                color: #1e3a8a;
            }

            /* Primary & Secondary Streamlit Buttons */
            .stButton > button {
                border-radius: 10px;
                font-weight: 600;
                padding: 0.55rem 1rem;
                transition: all 0.15s ease;
            }
            .stButton > button[kind="primary"] {
                background: linear-gradient(135deg, #1d4ed8 0%, #2563eb 100%);
                border: none;
                color: #ffffff;
                box-shadow: 0 4px 12px rgba(37, 99, 235, 0.25);
            }
            .stButton > button[kind="secondary"] {
                background-color: #ffffff;
                border: 1px solid #cbd5e1;
                color: #1e3a8a;
            }
            .stButton > button[kind="secondary"]:hover {
                border-color: #2563eb;
                background-color: #eff6ff;
            }
        </style>
        """,
        unsafe_allow_html=True,
    )
