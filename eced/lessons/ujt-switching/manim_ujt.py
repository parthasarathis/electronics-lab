from manim import *

class UjtSwitchingDerivation(Scene):
    def construct(self):
        title = Text("UJT Relaxation Oscillator", font_size=34, color=BLUE_B).to_edge(UP)
        self.play(Write(title))

        eq1 = MathTex(r"V_P = \eta V_{BB} + V_D", font_size=44).shift(UP * 1.0)
        eq2 = MathTex(r"T \approx R_T C_T \ln\left(\frac{1}{1 - \eta}\right)", font_size=44, color=YELLOW).next_to(eq1, DOWN, buff=0.5)
        self.play(Write(eq1))
        self.play(Write(eq2))
        self.wait(1.0)
