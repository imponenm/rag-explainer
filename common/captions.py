"""On-screen captions at the bottom of the frame."""
from manim import DOWN, FadeIn, FadeOut, Text

from .palette import FONT, TEXT

CAPTION_Y = -3.7


def make_caption(words, font_size=26):
    cap = Text(words, font=FONT, font_size=font_size, color=TEXT)
    cap.move_to([0, CAPTION_Y, 0])
    return cap


def swap_caption(scene, old, words, run_time=0.5):
    """Fade the old caption out and a new one in; returns the new caption."""
    new = make_caption(words)
    anims = [FadeIn(new, shift=DOWN * 0.1)]
    if old is not None:
        anims.insert(0, FadeOut(old, shift=DOWN * 0.1))
    scene.play(*anims, run_time=run_time)
    return new
