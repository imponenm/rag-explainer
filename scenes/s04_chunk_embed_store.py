"""Scenes 4 and 5: one page is chunked with overlap, embedded, and stored as rows."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from manim import (  # noqa: E402
    DOWN, LEFT, RIGHT, UP, Create, Dot, FadeIn, FadeOut, Indicate, Line, NumberPlane,
    Rectangle, RoundedRectangle, Scene, Text, Transform, TransformFromCopy, VGroup,
    Write, config,
)

from common.captions import swap_caption  # noqa: E402
from common.db_table import baseline_text  # noqa: E402
from common.palette import (  # noqa: E402
    ACCENT, BG, FONT, HIGHLIGHT, MONO, RULE, TABLE_COLORS, TEXT, TEXT_QUIET,
)
from common import sample_doc as doc  # noqa: E402

config.background_color = BG

CHUNK_COLORS = [ACCENT, "#F2A65A", "#83C167"]
LINE_H = 0.46
DOC_X = -6.4
DOC_TOP = 2.15


def line_y(i):
    return DOC_TOP - i * LINE_H


class ChunkEmbedStore(Scene):
    def construct(self):
        title = Text("Step 1: chunk, embed, store", font=FONT, font_size=30, color=TEXT)
        title.to_corner(UP + LEFT, buff=0.35)
        self.play(FadeIn(title))

        # --- the page -------------------------------------------------
        url = Text(doc.URL, font=MONO, font_size=16, color=TEXT_QUIET)
        url.move_to([DOC_X, DOC_TOP + 0.5, 0], aligned_edge=LEFT)
        lines = VGroup(*[
            baseline_text(t, line_y(i), DOC_X, LEFT, font=FONT, font_size=19, color=TEXT)
            for i, t in enumerate(doc.LINES)
        ])
        cap = swap_caption(self, None, "Start with one cleaned page")
        self.play(FadeIn(url), FadeIn(lines, lag_ratio=0.1), run_time=1.6)
        self.wait(0.8)

        # --- chunking with overlap -----------------------------------
        rects, labels = [], []
        left, right = DOC_X - 0.18, lines.get_right()[0] + 0.3
        for k, (a, b) in enumerate(doc.CHUNKS):
            top, bottom = line_y(a) + LINE_H / 2 - 0.02, line_y(b) - LINE_H / 2 + 0.02
            inset = 0.12 * k
            r = Rectangle(
                width=right - left - inset, height=top - bottom,
                stroke_color=CHUNK_COLORS[k], stroke_width=2.5,
                fill_color=CHUNK_COLORS[k], fill_opacity=0.10,
            ).move_to([(left + right - inset) / 2, (top + bottom) / 2, 0])
            s, e = doc.chunk_span(k)
            lab = VGroup(
                Text(f"chunk {k}", font=MONO, font_size=17, color=CHUNK_COLORS[k]),
                Text(f"chars {s}-{e}", font=MONO, font_size=14, color=TEXT_QUIET),
            ).arrange(DOWN, aligned_edge=LEFT, buff=0.08)
            lab.move_to([right + 0.15, (top + bottom) / 2, 0], aligned_edge=LEFT)
            rects.append(r)
            labels.append(lab)

        cap = swap_caption(self, cap, "Slice it into chunks of a few sentences")
        self.play(Create(rects[0]), FadeIn(labels[0]), run_time=1)
        self.wait(0.6)

        cut = VGroup(
            Line(lines[2].get_corner(DOWN + LEFT), lines[2].get_corner(DOWN + RIGHT)),
            Line(lines[3].get_corner(DOWN + LEFT), lines[3].get_corner(DOWN + RIGHT)),
        ).shift(DOWN * 0.06).set_stroke(HIGHLIGHT, 3)
        cap = swap_caption(self, cap, "But chunk 0 ends in the middle of a sentence")
        self.play(Create(cut[0]))
        self.play(Indicate(rects[0], color="#E05D5D", scale_factor=1.02))
        self.wait(0.6)

        cap = swap_caption(self, cap, "So chunk 1 starts one line early: the overlap")
        self.play(Create(rects[1]), FadeIn(labels[1]), run_time=1)
        self.play(Create(cut[1]))
        cap = swap_caption(self, cap, "Now the whole sentence lives in chunk 1")
        self.wait(1.4)
        self.play(FadeOut(cut))
        self.play(Create(rects[2]), FadeIn(labels[2]), run_time=1)
        cap = swap_caption(self, cap, "Each chunk remembers where it sits: char offsets")
        self.play(*[Indicate(l[1], color=HIGHLIGHT) for l in labels], run_time=1.2)
        self.wait(0.8)

        # --- embedding -------------------------------------------------
        plane = NumberPlane(
            x_range=[-3, 3, 1], y_range=[-1.5, 1.5, 1], x_length=5.2, y_length=2.6,
            background_line_style={"stroke_color": RULE, "stroke_width": 1, "stroke_opacity": 0.6},
            axis_config={"stroke_opacity": 0},
        ).move_to([3.85, 1.25, 0])
        frame = RoundedRectangle(corner_radius=0.1, width=5.4, height=2.8, stroke_color=RULE,
                                 stroke_width=1.5).move_to(plane)
        space_label = Text("meaning-space (2D sketch of 1,536 dims)", font=FONT, font_size=15,
                           color=TEXT_QUIET).next_to(frame, UP, buff=0.1)

        others = VGroup()
        for (x, y), name in (((-2.2, 0.8), "coverage"), ((-1.9, -0.9), "support"),
                             ((2.2, -0.9), "billing")):
            for dx, dy in ((0, 0), (0.35, 0.2), (-0.25, 0.3), (0.2, -0.3)):
                others.add(Dot(plane.c2p(x + dx, y + dy), radius=0.05, color=TEXT_QUIET))
            others.add(Text(name, font=FONT, font_size=14, color=TEXT_QUIET)
                       .next_to(plane.c2p(x, y - 0.1), DOWN, buff=0.18))

        cap = swap_caption(self, cap, "An embedding model turns each chunk into 1,536 numbers")
        self.play(Create(frame), FadeIn(plane), FadeIn(space_label), FadeIn(others), run_time=1.2)

        spots = [(0.3, 0.75), (0.6, 0.55), (1.1, 0.95)]
        dots = []
        for k, (a, b) in enumerate(doc.CHUNKS):
            vec = Text(doc.VECTORS[k], font=MONO, font_size=18, color=CHUNK_COLORS[k])
            vec.move_to([3.85, -0.55, 0])
            self.play(TransformFromCopy(VGroup(*lines[a:b + 1]), vec), run_time=1.0)
            d = Dot(plane.c2p(*spots[k]), radius=0.09, color=CHUNK_COLORS[k])
            self.play(Transform(vec, d), run_time=0.8)
            dots.append(vec)
            if k == 0:
                cap = swap_caption(self, cap, "Those numbers are a point: similar meaning lands nearby")

        pricing = Text("pricing", font=FONT, font_size=14, color=TEXT).next_to(
            plane.c2p(0.6, 0.95), UP, buff=0.12)
        self.play(FadeIn(pricing))
        self.wait(0.8)

        # --- storing ---------------------------------------------------
        cols = [("chunk_index", 1.55), ("char_start", 1.4), ("char_end", 1.2),
                ("content", 3.4), ("embedding", 2.5), ("tsv", 2.6)]
        x0, y0, rh = -6.65, -1.6, 0.42
        xs, x = [], x0
        for _, w in cols:
            xs.append(x)
            x += w
        header = VGroup(*[
            baseline_text(n, y0, xs[i] + 0.1, LEFT, font=MONO, font_size=15, color=TABLE_COLORS["chunks"])
            for i, (n, _) in enumerate(cols)
        ])
        rule = Line([x0, y0 - rh / 2, 0], [x, y0 - rh / 2, 0], stroke_color=TABLE_COLORS["chunks"],
                    stroke_width=1.5)
        name = Text("chunks", font=MONO, font_size=18, color=TABLE_COLORS["chunks"], weight="BOLD")
        name.next_to([x0, y0 + 0.2, 0], UP + RIGHT, buff=0.05).shift(RIGHT * 0.05)

        cap = swap_caption(self, cap, "Each chunk becomes one row in the chunks table")
        self.play(FadeIn(name), FadeIn(header), Create(rule), run_time=1)

        for k in range(3):
            y = y0 - rh * (k + 1)
            s, e = doc.chunk_span(k)
            a, _ = doc.CHUNKS[k]
            content = doc.LINES[a][:24] + "..."
            vals = [str(k), str(s), str(e), content, doc.VECTORS[k][:12] + " ...]", doc.TSV[k][:18] + "..."]
            row = VGroup(*[
                baseline_text(v, y, xs[i] + 0.1, LEFT, font=MONO, font_size=14,
                              color=CHUNK_COLORS[k] if i == 4 else TEXT)
                for i, v in enumerate(vals)
            ])
            band = Rectangle(width=x - x0, height=rh - 0.04, stroke_width=0,
                             fill_color=CHUNK_COLORS[k], fill_opacity=0.08).move_to([(x0 + x) / 2, y, 0])
            self.play(
                TransformFromCopy(rects[k], band),
                TransformFromCopy(VGroup(*lines[a:a + 1]), row[3]),
                TransformFromCopy(dots[k], row[4]),
                FadeIn(VGroup(row[0], row[1], row[2], row[5])),
                run_time=1.1,
            )
            if k == 0:
                cap = swap_caption(self, cap, "Offsets, text, the vector, and keywords for full-text search")
        self.wait(1)
        cap = swap_caption(self, cap, "One page, three overlapping chunks, three rows")
        self.wait(2)
