"""Tiny shared helpers for the site content modules."""

from __future__ import annotations


def S(name: str, type_: str, unit_zh: str = "—", note_zh: str = "",
      unit_en: str = "—", note_en: str = "") -> dict:
    """One schema column: name, Arrow type, unit + note in both languages."""
    return {
        "n": name,
        "t": type_,
        "uz": unit_zh or "—",
        "nz": note_zh,
        "ue": unit_en or "—",
        "ne": note_en,
    }
