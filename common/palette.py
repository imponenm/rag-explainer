"""Shared colours and fonts for every scene, so the video reads as one system."""

BG = "#14161A"

TEXT = "#ECEEF2"
TEXT_QUIET = "#8A909C"
RULE = "#3A3F4A"

ACCENT = "#58C4DD"      # the thing to look at right now
HIGHLIGHT = "#FFD45C"   # a column or value being called out

# One colour per kind of thing, reused in every scene.
TABLE_COLORS = {
    "sync_runs": "#9A8CD9",
    "documents": "#6FB3F2",
    "chunks": ACCENT,
    "scopes": "#83C167",
    "scope_profiles": "#5FAF8F",
    "generations": "#F2A65A",
}

# Scope colours: the dots stamped onto chunks.
SCOPE_COLORS = {
    "sales": "#83C167",
    "support": "#E07A9B",
    "public": "#A0A6B2",
}

FONT = "Inter"
MONO = "DejaVu Sans Mono"
