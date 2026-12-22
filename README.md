# RAG explainer animations

Two Manim Community Edition scenes that explain a pgvector + hybrid search RAG service:

| Scene | File | Class | Shows |
| --- | --- | --- | --- |
| Chunk, embed, store | `scenes/s04_chunk_embed_store.py` | `ChunkEmbedStore` | A page split into overlapping chunks, embedded, and written to the `chunks` table |
| Search, retrieve, expand | `scenes/s08_search_expand.py` | `SearchExpand` | Scope filter, vector + keyword search, rank fusion, then neighbour expansion with the overlap trimmed |

## Setup

Requires Python 3.11 or newer. No LaTeX or separate ffmpeg install is needed; Manim 0.22 encodes video through PyAV.

**Windows (PowerShell)**

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

If activation is blocked by execution policy, run `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned` once, or use `.\.venv\Scripts\activate.bat` from cmd.

**macOS**

```bash
brew install pkg-config cairo pango
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
```

**Linux (Debian/Ubuntu)**

```bash
sudo apt install libcairo2-dev libpango1.0-dev pkg-config python3-dev
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
```

### Fonts

The scenes use **Inter** (titles, captions) and **DejaVu Sans Mono** (table and code text). Install both before rendering:

- Inter: https://rsms.me/inter/ (or Google Fonts)
- DejaVu Sans Mono: https://dejavu-fonts.github.io/

On Windows, right-click each `.ttf` and choose "Install for all users". If a font is missing, Manim silently falls back to another one and the layout spacing will be off. To use different fonts, change `FONT` and `MONO` in `common/palette.py`.

## Render

Run from the repo root (the scenes import `common/` relative to it):

```bash
# fast preview (480p15), opens the video when done
manim -pql scenes/s04_chunk_embed_store.py ChunkEmbedStore
manim -pql scenes/s08_search_expand.py SearchExpand

# draft quality used for the shared drafts (720p30)
manim -qm scenes/s04_chunk_embed_store.py ChunkEmbedStore

# final (1080p60)
manim -qh scenes/s04_chunk_embed_store.py ChunkEmbedStore
manim -qh scenes/s08_search_expand.py SearchExpand
```

Output lands in `media/videos/<file>/<quality>/<Class>.mp4`. `media/` is build output; don't commit it.

## Layout

- `common/palette.py`: every colour and font in one place
- `common/sample_doc.py`: the fictional pricing page both scenes follow, its chunk boundaries and real character offsets
- `common/db_table.py`: `DbTable` card plus `baseline_text`, which keeps rows of text on a shared baseline
- `common/captions.py`: bottom-of-frame captions
- `scenes/`: one scene per file

## Notes

- The dot positions in the embedding space are a hand-placed 2D sketch, not a projection of real embeddings. Vector values and tsvector lexemes are illustrative.
- Character offsets for the pricing page are computed from `sample_doc.py`, so they stay correct if you edit the text.
- The page and company are fictional; keep it that way in anything shared outside the team.
