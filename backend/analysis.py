"""Tender document analysis stubs."""

from typing import Dict, Any


def get_placeholder_summary() -> Dict[str, Any]:
    """Return sample overview metrics for the home dashboard."""
    return {
        "tenders_scanned": 0,
        "risk_flags": 0,
        "avg_match_score": "—",
        "status": "Ready",
    }
