import json
from pathlib import Path

from manim import *


CASES = json.loads(Path(__file__).with_name("rlc-cases.json").read_text(encoding="utf-8"))


class RlcDamping(Scene):
    def construct(self):
        title = Text("RLC damping and step response", font_size=40).to_edge(UP)
        self.play(Write(title), run_time=2)
        diagram = VGroup(
            MathTex(r"V_s"), MathTex(r"\longrightarrow"), MathTex(r"R"),
            MathTex(r"\longrightarrow"), MathTex(r"L"), MathTex(r"\longrightarrow"),
            MathTex(r"C")
        ).arrange(RIGHT, buff=0.42).shift(UP * 1.35)
        note = Text("Series loop · one clockwise current · passive voltage drops", font_size=26)
        note.next_to(diagram, DOWN)
        self.play(FadeIn(diagram, note), run_time=2)
        kvl = MathTex(r"V_s = v_R+v_L+v_C").shift(DOWN * 0.55)
        self.play(Write(kvl), run_time=2)
        self.wait(6)

        terms = MathTex(r"V_s = Ri + L\,\frac{di}{dt}+v_C").move_to(kvl)
        self.play(TransformMatchingTex(kvl, terms), run_time=2)
        relation = MathTex(r"i=C\,\frac{dv_C}{dt}").next_to(terms, DOWN, buff=0.45)
        self.play(Write(relation), run_time=2)
        self.wait(5)
        ode = MathTex(r"LC\,\frac{d^2v_C}{dt^2}+RC\,\frac{dv_C}{dt}+v_C=V_s").move_to(terms)
        self.play(TransformMatchingTex(terms, ode), FadeOut(relation), run_time=3)
        self.wait(6)

        characteristic = MathTex(r"s^2+2\alpha s+\omega_0^2=0").shift(UP * 0.7)
        definitions = MathTex(r"\alpha=\frac{R}{2L}\qquad \omega_0=\frac{1}{\sqrt{LC}}"
                              r"\qquad\zeta=\frac{\alpha}{\omega_0}").next_to(characteristic, DOWN, buff=0.55)
        roots = MathTex(r"s_{1,2}=-\alpha\pm\sqrt{\alpha^2-\omega_0^2}").next_to(definitions, DOWN, buff=0.5)
        self.play(FadeOut(diagram, note, ode), Write(characteristic), run_time=2)
        self.play(Write(definitions), Write(roots), run_time=3)
        self.wait(8)
        regimes = VGroup(
            MathTex(r"\zeta<1:\ \text{complex conjugate poles}"),
            MathTex(r"\zeta=1:\ \text{repeated real pole}"),
            MathTex(r"\zeta>1:\ \text{distinct real poles}")
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.45)
        self.play(FadeOut(characteristic, definitions, roots), FadeIn(regimes), run_time=2)
        self.wait(8)

        axes = Axes(x_range=[0, 81, 20], y_range=[0, 16, 4], x_length=9.0, y_length=4.0,
                    tips=False, axis_config={"include_numbers": True, "font_size": 23}).shift(DOWN * 0.25)
        labels = axes.get_axis_labels(Text("Time (ms)", font_size=22), MathTex(r"v_C\ (\mathrm{V})", font_size=27))
        legend = VGroup()
        self.play(FadeOut(regimes), Create(axes), FadeIn(labels), run_time=2)
        for case, color in zip(CASES, (BLUE_C, TEAL_C, GOLD_C)):
            points = [axes.c2p(1000 * time, pair[0]) for time, pair in zip(case["times"], case["samples"])]
            curve = VMobject(color=color).set_points_as_corners(points)
            entry = Text(f'{case["regime"]}: {case["circuit"]["R"]:.1f} Ω', font_size=23, color=color)
            entry.to_edge(DOWN).shift((len(legend) - 1) * RIGHT * 3.8)
            legend.add(entry)
            self.play(Create(curve), FadeIn(entry), run_time=2)
            self.wait(2)
        final_value = DashedLine(axes.c2p(0, 10), axes.c2p(80, 10), color=GREY_B)
        self.play(Create(final_value), run_time=1)
        self.wait(9)

