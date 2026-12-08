from manim import *

class PnDiodeDerivation(Scene):
    def construct(self):
        title = Text("PN Junction Diode & Load Line", font_size=34, color=BLUE_B).to_edge(UP)
        self.play(Write(title))

        eq1 = MathTex(r"I_D = I_S \left(e^{\frac{V_D}{n V_T}} - 1\right)", font_size=44).shift(UP * 1.1)
        eq2 = MathTex(r"I_D = \frac{V_s - V_D}{R}", font_size=44, color=YELLOW).next_to(eq1, DOWN, buff=0.5)
        self.play(Write(eq1))
        self.play(Write(eq2))
        self.wait(0.8)

        approx = MathTex(r"\text{Piecewise-Linear: } V_D \approx 0.7\,\text{V} \implies I_D \approx \frac{V_s - 0.7}{R}", font_size=36, color=GREEN_B).shift(DOWN * 1.1)
        self.play(Write(approx))
        self.wait(1.0)
