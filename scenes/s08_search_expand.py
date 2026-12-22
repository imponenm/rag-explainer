"""Scenes 7 to 9 plus expansion: one question goes through hybrid search,
then its top hit is widened with neighbouring chunks and the overlap trimmed."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from manim import (  # noqa: E402
    DOWN, LEFT, RIGHT, UP, Circle, Create, Dot, FadeIn, FadeOut, GrowFromCenter, Indicate,
    Line, NumberPlane, Rectangle, RoundedRectangle, Scene, Star, Text, Transform,
    TransformFromCopy, VGroup, Write, config,
)

from common.captions import swap_caption  # noqa: E402
from common.db_table import baseline_text  # noqa: E402
from common.palette import (  # noqa: E402
    ACCENT, BG, FONT, HIGHLIGHT, MONO, RULE, SCOPE_COLORS, TEXT, TEXT_QUIET,
)
from common import sample_doc as doc  # noqa: E402

config.background_color = BG

CHUNK_COLORS = [ACCENT, "#F2A65A", "#83C167"]
QUERY = "discount for 50+ lines"

# name, plane position, scope.  Positions are a 2D sketch, not a real projection.
POINTS = [
    ("pricing/0", (0.7, 1.3), "sales"),
    ("pricing/1", (1.1, 0.9), "sales"),
    ("pricing/2", (1.75, 1.35), "sales"),
    ("plans/3", (0.3, 0.5), "public"),
    ("faq/4", (2.1, 0.1), "public"),
    ("coverage", (-2.1, 1.4), "public"), ("coverage", (-1.6, 0.9), "public"),
    ("coverage", (-1.2, 1.6), "public"),
    ("support", (-1.5, -1.0), "support"), ("support", (-0.8, -1.6), "support"),
    ("support", (-0.4, -1.1), "support"), ("support", (-1.2, -1.9), "support"),
    ("support", (0.2, -1.7), "support"),
    ("billing", (1.6, -1.2), "public"), ("billing", (2.3, -1.8), "public"),
    ("billing", (2.6, -1.0), "public"),
]
LABELED = {"pricing/0", "pricing/1", "pricing/2", "plans/3", "faq/4"}
Q = (1.2, 1.15)

VECTOR_RANKS = ["pricing/1", "pricing/0", "pricing/2", "plans/3"]
KEYWORD_RANKS = ["pricing/1", "faq/4"]


def rrf(name):
    s = 0.0
    for ranks in (VECTOR_RANKS, KEYWORD_RANKS):
        if name in ranks:
            s += 1 / (60 + ranks.index(name) + 1)
    return s


def rank_list(title, items, x, y, color, extra=None):
    head = Text(title, font=FONT, font_size=20, color=color, weight="BOLD")
    head.move_to([x, y, 0], aligned_edge=LEFT)
    rows = VGroup()
    for i, name in enumerate(items):
        t = f"{i + 1}  {name}" if extra is None else f"{i + 1}  {name:<10} {extra(name):.4f}"
        rows.add(baseline_text(t, y - 0.42 * (i + 1), x, LEFT, font=MONO, font_size=17, color=TEXT))
    return head, rows


class SearchExpand(Scene):
    def construct(self):
        title = Text("Step 2: search, retrieve, expand", font=FONT, font_size=30, color=TEXT)
        title.to_corner(UP + LEFT, buff=0.35)
        self.play(FadeIn(title))

        # --- the question ------------------------------------------------
        q_box = VGroup(
            Text(f"“{QUERY}”", font=FONT, font_size=24, color=TEXT),
            Text("profile: sales-assistant  →  scopes: sales, public", font=MONO,
                 font_size=15, color=TEXT_QUIET),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.12)
        q_box.move_to([0.6, 3.3, 0], aligned_edge=LEFT + UP)
        cap = swap_caption(self, None, "A sales app asks a question through its scope profile")
        self.play(FadeIn(q_box, shift=DOWN * 0.2), run_time=1)

        # --- the space ---------------------------------------------------
        plane = NumberPlane(
            x_range=[-3, 3, 1], y_range=[-2.4, 2.4, 1], x_length=6.0, y_length=4.8,
            background_line_style={"stroke_color": RULE, "stroke_width": 1, "stroke_opacity": 0.6},
            axis_config={"stroke_opacity": 0},
        ).move_to([-3.4, -0.55, 0])
        frame = RoundedRectangle(corner_radius=0.1, width=6.2, height=5.0, stroke_color=RULE,
                                 stroke_width=1.5).move_to(plane)
        dots, labels = {}, VGroup()
        all_dots = VGroup()
        for i, (name, (x, y), scope) in enumerate(POINTS):
            d = Dot(plane.c2p(x, y), radius=0.08, color=SCOPE_COLORS[scope])
            all_dots.add(d)
            if name in LABELED:
                dots[name] = d
                side = {"pricing/0": LEFT, "pricing/2": RIGHT, "pricing/1": DOWN,
                        "plans/3": DOWN, "faq/4": RIGHT}[name]
                labels.add(Text(name, font=MONO, font_size=13, color=TEXT_QUIET)
                           .next_to(d, side, buff=0.1))
        legend = VGroup(*[
            VGroup(Dot(radius=0.06, color=SCOPE_COLORS[s]),
                   Text(s, font=FONT, font_size=14, color=TEXT_QUIET)).arrange(RIGHT, buff=0.1)
            for s in ("sales", "public", "support")
        ]).arrange(RIGHT, buff=0.35).next_to(frame, DOWN, buff=0.12)
        self.play(Create(frame), FadeIn(plane), FadeIn(all_dots, lag_ratio=0.03), FadeIn(labels),
                  FadeIn(legend), run_time=1.5)

        # --- scope filter -------------------------------------------------
        cap = swap_caption(self, cap, "First, only chunks in those scopes are searchable")
        support = VGroup(*[all_dots[i] for i, p in enumerate(POINTS) if p[2] == "support"])
        self.play(support.animate.set_opacity(0.15), run_time=1)
        self.wait(0.6)

        # --- embed the question -------------------------------------------
        cap = swap_caption(self, cap, "The question is embedded with the same model")
        star = Star(n=5, outer_radius=0.16, color=HIGHLIGHT, fill_opacity=1).move_to(plane.c2p(*Q))
        self.play(TransformFromCopy(q_box[0], star), run_time=1.2)
        self.wait(0.4)

        # --- vector search ------------------------------------------------
        cap = swap_caption(self, cap, "Vector search: the nearest points by meaning")
        ring = Circle(radius=0.01, color=HIGHLIGHT, stroke_width=2).move_to(star)
        self.add(ring)
        self.play(ring.animate.scale_to_fit_width(2 * 1.15 * plane.x_length / 6), run_time=1.6)
        v_head, v_rows = rank_list("Vector search", VECTOR_RANKS, 0.6, 1.95, ACCENT)
        self.play(FadeIn(v_head))
        for i, name in enumerate(VECTOR_RANKS):
            self.play(Indicate(dots[name], color=ACCENT, scale_factor=1.6),
                      TransformFromCopy(dots[name], v_rows[i]), run_time=0.55)
        self.wait(0.4)

        # --- keyword search -----------------------------------------------
        cap = swap_caption(self, cap, "Keyword search: chunks containing every query term")
        k_head, k_rows = rank_list("Keyword search", KEYWORD_RANKS, 3.75, 1.95, HIGHLIGHT)
        tsq = Text("'discount' & '50' & 'line'", font=MONO, font_size=15, color=TEXT_QUIET)
        tsq.move_to([3.75, 1.55, 0], aligned_edge=LEFT)
        k_rows.shift(DOWN * 0.3)
        self.play(FadeIn(k_head), FadeIn(tsq))
        for i, name in enumerate(KEYWORD_RANKS):
            self.play(Indicate(dots[name], color=HIGHLIGHT, scale_factor=1.6),
                      TransformFromCopy(dots[name], k_rows[i]), run_time=0.55)
        cap = swap_caption(self, cap, "faq/4 says “50 lines” exactly but sits farther away in meaning")
        self.play(Indicate(k_rows[1], color=HIGHLIGHT), run_time=1.2)
        self.wait(0.8)

        # --- fusion -------------------------------------------------------
        fused = sorted(set(VECTOR_RANKS) | set(KEYWORD_RANKS), key=rrf, reverse=True)
        f_head, f_rows = rank_list("Fused: 1 / (60 + rank), summed", fused, 0.6, -0.55,
                                   TEXT, extra=rrf)
        cap = swap_caption(self, cap, "Fuse the two lists by rank: hits in both rise to the top")
        self.play(FadeIn(f_head))
        self.play(*[TransformFromCopy(VGroup(*[r for r, n in zip(v_rows, VECTOR_RANKS) if n == name] +
                                             [r for r, n in zip(k_rows, KEYWORD_RANKS) if n == name]),
                                      f_rows[i]) for i, name in enumerate(fused)], run_time=1.4)
        top_box = Rectangle(width=4.2, height=0.38, stroke_color=HIGHLIGHT, stroke_width=2)
        top_box.move_to(f_rows[0]).align_to(f_rows[0], LEFT).shift(LEFT * 0.08)
        self.play(Create(top_box))
        self.wait(1.2)

        # --- neighbour expansion -----------------------------------------
        keep = VGroup(title)
        self.play(*[FadeOut(m) for m in self.mobjects if m not in keep], run_time=0.8)
        cap = swap_caption(self, None, "The top hit is one chunk. Is that enough context?")

        sql = Text("WHERE document_id = :doc AND chunk_index BETWEEN 0 AND 2",
                   font=MONO, font_size=16, color=TEXT_QUIET).move_to([0, 2.55, 0])

        strips = []
        for k, (a, b) in enumerate(doc.CHUNKS):
            y_top = 1.8 - k * 1.55
            ls = VGroup(*[
                baseline_text(doc.LINES[i], y_top - (i - a) * 0.42, -5.2, LEFT,
                              font=FONT, font_size=19, color=TEXT)
                for i in range(a, b + 1)
            ])
            box = Rectangle(width=6.0, height=1.32, stroke_color=CHUNK_COLORS[k], stroke_width=2,
                            fill_color=CHUNK_COLORS[k], fill_opacity=0.08)
            box.move_to([-5.35 + 3.0, y_top - 0.42, 0])
            s, e = doc.chunk_span(k)
            tag = Text(f"pricing/{k}   chars {s}-{e}", font=MONO, font_size=14,
                       color=CHUNK_COLORS[k]).next_to(box, RIGHT, buff=0.2).align_to(box, UP)
            strips.append((box, ls, tag))

        b1, l1, t1 = strips[1]
        self.play(Create(b1), FadeIn(l1), FadeIn(t1), run_time=1)
        self.wait(0.6)
        cap = swap_caption(self, cap, "Fetch its neighbours: chunk_index ± 1, same document")
        self.play(FadeIn(sql))
        for k in (0, 2):
            b, l, t = strips[k]
            self.play(Create(b), FadeIn(l, shift=(DOWN if k == 0 else UP) * 0.2), FadeIn(t), run_time=0.9)
        self.wait(0.6)

        # highlight duplicated lines (the overlap)
        cap = swap_caption(self, cap, "The overlap lines appear twice: once in each chunk")
        dupes = [(strips[0][1][2], strips[1][1][0]), (strips[1][1][2], strips[2][1][0])]
        marks = VGroup()
        for first, second in dupes:
            for m in (first, second):
                marks.add(Line(m.get_corner(DOWN + LEFT), m.get_corner(DOWN + RIGHT))
                          .shift(DOWN * 0.06).set_stroke(HIGHLIGHT, 3))
        self.play(Create(marks), run_time=1)
        s1, e1 = doc.line_span(2)
        s2, e2 = doc.line_span(4)
        why = Text(f"duplicated spans: chars {s1}-{e1} and {s2}-{e2}", font=MONO, font_size=15,
                   color=HIGHLIGHT).move_to([0, -3.05, 0])
        self.play(FadeIn(why))
        self.wait(1)

        # trim by offsets and stitch
        cap = swap_caption(self, cap, "Trim the repeats using the offsets, then stitch")
        drop = VGroup(strips[1][1][0], strips[2][1][0])
        self.play(FadeOut(drop), FadeOut(marks), FadeOut(why), run_time=0.8)

        survivors = [strips[0][1][0], strips[0][1][1], strips[0][1][2],
                     strips[1][1][1], strips[1][1][2], strips[2][1][1], strips[2][1][2]]
        targets = VGroup(*[
            baseline_text(t, 1.7 - i * 0.44, -5.2, LEFT, font=FONT, font_size=19, color=TEXT)
            for i, t in enumerate(doc.LINES)
        ])
        passage = RoundedRectangle(corner_radius=0.1, width=6.4, height=0.44 * 7 + 0.3,
                                   stroke_color=HIGHLIGHT, stroke_width=2,
                                   fill_color=HIGHLIGHT, fill_opacity=0.05)
        passage.move_to([-5.35 + 3.15, 1.7 - 0.44 * 3, 0])
        self.play(
            *[Transform(m, t) for m, t in zip(survivors, targets)],
            *[FadeOut(VGroup(b, t)) for b, _, t in strips],
            FadeOut(sql),
            run_time=1.4,
        )
        self.play(Create(passage))
        src = Text(f"source: {doc.URL}  (chars 0-{len(doc.TEXT)})", font=MONO, font_size=14,
                   color=TEXT_QUIET).next_to(passage, DOWN, buff=0.15).align_to(passage, LEFT)
        self.play(FadeIn(src))

        prompt = RoundedRectangle(corner_radius=0.12, width=4.4, height=2.6, stroke_color=ACCENT,
                                  stroke_width=2).move_to([4.2, 0.4, 0])
        p_label = Text("prompt", font=FONT, font_size=22, color=ACCENT).next_to(prompt, UP, buff=0.12)
        cap = swap_caption(self, cap, "One clean passage, with its URL, goes into the prompt")
        self.play(Create(prompt), FadeIn(p_label))
        self.play(TransformFromCopy(VGroup(*survivors), VGroup(*[
            Line(LEFT * 1.7, RIGHT * (1.7 - 0.3 * (i % 3)), stroke_color=TEXT_QUIET, stroke_width=3)
            .move_to(prompt.get_center() + UP * (0.8 - i * 0.27) + LEFT * 0.15 * (i % 3))
            for i in range(7)
        ])), run_time=1.4)
        self.wait(2)
