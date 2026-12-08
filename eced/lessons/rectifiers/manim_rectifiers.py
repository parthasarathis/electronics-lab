from manim import *

class RectifiersDerivation(Scene):
    def construct(self):
        title = Text("Full-Wave Bridge Rectifier & Filter", font_size=34, color=BLUE_B).to_edge(UP)
        self.play(Write(title))

        eq1 = MathTex(r"V_{\text{dc}} = \frac{2 V_m}{\pi} \approx 0.637 V_m", font_size=42).shift(UP * 1.0)
        eq2 = MathTex(r"\Delta V_r \approx \frac{I_{\text{dc}}}{2 f C}", font_size=42, color=YELLOW).next_to(eq1, DOWN, buff=0.5)
        self.play(Write(eq1))
        self.play(Write(eq2))
        self.wait(1.0)
