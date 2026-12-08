from manim import *

class OhmsLawDerivation(Scene):
    def construct(self):
        title = Text("Ohm's Law & Voltage Division", font_size=36, color=BLUE_B).to_edge(UP)
        self.play(Write(title))

        eq1 = MathTex(r"V", r"=", r"I", r"R", font_size=54)
        self.play(Write(eq1))
        self.wait(0.6)

        eq2 = MathTex(r"I", r"=", r"\frac{V_s}{R_1 + R_2}", font_size=50)
        self.play(TransformMatchingTex(eq1, eq2))
        self.wait(0.6)

        eq3 = MathTex(r"V_{\text{out}}", r"=", r"I R_2", r"=", r"V_s \frac{R_2}{R_1 + R_2}", font_size=48)
        self.play(TransformMatchingTex(eq2, eq3))
        self.wait(0.8)

        # V-I slope plot
        self.play(eq3.animate.to_edge(UP, buff=1.1).scale(0.8))
        ax = Axes(
            x_range=[0, 10, 2],
            y_range=[0, 5, 1],
            x_length=6,
            y_length=3.2,
            axis_config={"include_numbers": True},
        ).shift(DOWN * 0.8)
        labels = ax.get_axis_labels(x_label="V (V)", y_label="I (A)")
        line = ax.plot(lambda v: v / 2.5, color=YELLOW)
        slope_lbl = MathTex(r"\text{Slope} = \frac{1}{R}", font_size=34, color=YELLOW).next_to(ax, RIGHT, buff=0.3)

        self.play(Create(ax), Write(labels))
        self.play(Create(line), Write(slope_lbl))
        self.wait(1.0)
