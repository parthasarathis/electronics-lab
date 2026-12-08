from manim import *

class SourceTransformationDerivation(Scene):
    def construct(self):
        title = Text("Source Transformation", font_size=34, color=BLUE_B).to_edge(UP)
        self.play(Write(title))

        eq1 = MathTex(r"V_s", r"=", r"I_s R_s", font_size=48).shift(UP * 1.1)
        eq2 = MathTex(r"I_s", r"=", r"\frac{V_s}{R_s}", font_size=48).next_to(eq1, DOWN, buff=0.5)
        self.play(Write(eq1))
        self.wait(0.5)
        self.play(Write(eq2))
        self.wait(0.8)

        load_eq = MathTex(
            r"V_L = V_s \frac{R_L}{R_s + R_L} = \left(I_s R_s\right) \frac{R_L}{R_s + R_L}",
            font_size=38,
            color=YELLOW,
        ).shift(DOWN * 1.1)
        self.play(Write(load_eq))
        self.wait(1.0)
