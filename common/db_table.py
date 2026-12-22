"""A database table drawn as a card: a coloured name bar and one line per column.

Reused by every scene that shows the schema, so tables always look the same.
"""
from manim import (
    DOWN, LEFT, RIGHT, UP, AnimationGroup, Create, FadeIn, LaggedStart,
    Line, RoundedRectangle, SurroundingRectangle, Text, VGroup, Write,
)

from .palette import MONO, RULE, TEXT, TEXT_QUIET

ROW_H = 0.32
PAD_X = 0.22


def baseline_text(words, y, x, aligned_edge, **kwargs):
    """Text placed so every row shares a baseline, whatever letters it has.

    A tall bar glyph is prepended to give each label the same vertical extent,
    positioned, then dropped.
    """
    full = Text("|" + words, **kwargs)
    full.move_to([x, y, 0], aligned_edge=aligned_edge)
    bar, glyphs = full[0], VGroup(*full[1:])
    if (aligned_edge == LEFT).all():
        glyphs.shift(LEFT * (glyphs.get_left()[0] - x))
    else:
        glyphs.shift(RIGHT * (x - glyphs.get_right()[0]))
    return glyphs


class DbTable(VGroup):
    def __init__(self, name, columns, color, width=3.6, font_size=18, **kwargs):
        """columns: list of column names, or (name, type) pairs."""
        super().__init__(**kwargs)
        self.table_name = name
        self.color = color
        self._rows = {}

        header_h = 0.5
        body_h = ROW_H * len(columns) + 0.18
        height = header_h + body_h

        self.frame = RoundedRectangle(
            corner_radius=0.12, width=width, height=height,
            stroke_color=color, stroke_width=2,
            fill_color=color, fill_opacity=0.06,
        )
        top = self.frame.get_top()

        self.title = Text("|" + name, font=MONO, font_size=font_size + 4, color=color, weight="BOLD")
        self.title.move_to(top + DOWN * header_h / 2)
        self.title = VGroup(*self.title[1:]).move_to(
            [self.frame.get_center()[0], self.title.get_center()[1], 0])
        self.divider = Line(
            top + DOWN * header_h + LEFT * width / 2,
            top + DOWN * header_h + RIGHT * width / 2,
            stroke_color=color, stroke_width=1.5,
        )

        self.body = VGroup()
        y = top[1] - header_h - 0.09 - ROW_H / 2
        left_x = self.frame.get_left()[0] + PAD_X
        right_x = self.frame.get_right()[0] - PAD_X
        for col in columns:
            col_name, col_type = col if isinstance(col, tuple) else (col, None)
            label = baseline_text(col_name, y, left_x, LEFT,
                                  font=MONO, font_size=font_size, color=TEXT)
            row = VGroup(label)
            if col_type:
                t = baseline_text(col_type, y, right_x, RIGHT,
                                  font=MONO, font_size=font_size - 3, color=TEXT_QUIET)
                row.add(t)
            self._rows[col_name] = row
            self.body.add(row)
            y -= ROW_H

        self.add(self.frame, self.title, self.divider, self.body)

    # --- lookups -------------------------------------------------------
    def row(self, column):
        return self._rows[column]

    def row_point(self, column, side=RIGHT):
        """Point on the table's edge level with a column, for drawing arrows."""
        y = self._rows[column].get_center()[1]
        edge = self.frame.get_right() if (side == RIGHT).all() else self.frame.get_left()
        return [edge[0], y, 0]

    # --- animations ----------------------------------------------------
    def build(self, lag=0.08):
        return AnimationGroup(
            Create(self.frame),
            Write(self.title),
            Create(self.divider),
            LaggedStart(*[FadeIn(r, shift=RIGHT * 0.15) for r in self.body], lag_ratio=lag),
            lag_ratio=0.25,
        )

    def highlight(self, column, color):
        """Box around one column row; returns (box, animation)."""
        box = SurroundingRectangle(
            self._rows[column], color=color, buff=0.06, corner_radius=0.05, stroke_width=2,
        )
        box.stretch_to_fit_width(self.frame.width - 0.16).move_to(
            [self.frame.get_center()[0], self._rows[column].get_center()[1], 0]
        )
        return box, Create(box)
