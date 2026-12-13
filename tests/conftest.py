"""Shared bootstrap for the PWK smoke suite.

Fixture provenance: the suite reads the real committed `prefaces/` editions
and scan mirror; it writes only inside pytest's `tmp_path`.
"""
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
