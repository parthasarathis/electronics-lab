from manim import *

class ThyristorFamilyDerivation(Scene):
    def construct(self):
        title = Text("SCR & TRIAC Phase Control", font_size=34, color=BLUE_B).to_edge(UP)
        self.play(Write(title))

        eq1 = MathTex(r"V_{\text{rms}}(\alpha) = V_m \sqrt{\frac{1}{2\pi}\left[(\pi - \alpha) + \frac{\sin(2\alpha)}{2}\right]}", font_size=36).shift(UP * 1.0)
        eq2 = MathTex(r"P_L(\alpha) = \frac{V_{\text{rms}}^2(\alpha)}{R_L}", font_size=40, color=YELLOW).next_to(eq1, DOWN, buff=0.5)
        self.play(Write(eq1))
        self.play(Write(eq2))
        self.wait(1.0)
