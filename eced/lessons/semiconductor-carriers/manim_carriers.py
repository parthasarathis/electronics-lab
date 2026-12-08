from manim import *

class SemiconductorCarriersDerivation(Scene):
    def construct(self):
        title = Text("Semiconductor Carriers & Mass-Action Law", font_size=32, color=BLUE_B).to_edge(UP)
        self.play(Write(title))

        eq1 = MathTex(r"n \cdot p = n_i^2", font_size=48).shift(UP * 1.0)
        eq2 = MathTex(r"\text{n-type: } n \approx N_D, \quad p \approx \frac{n_i^2}{N_D}", font_size=38, color=YELLOW).next_to(eq1, DOWN, buff=0.5)
        self.play(Write(eq1))
        self.play(Write(eq2))
        self.wait(1.0)
