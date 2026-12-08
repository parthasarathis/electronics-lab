from manim import *

class BjtSwitchDerivation(Scene):
    def construct(self):
        title = Text("BJT Low-Side Switch (Saturation)", font_size=34, color=BLUE_B).to_edge(UP)
        self.play(Write(title))

        eq1 = MathTex(r"I_{C,\text{sat}} = \frac{V_{CC} - V_{CE,\text{sat}}}{R_C}", font_size=42).shift(UP * 1.0)
        eq2 = MathTex(r"I_B > \frac{I_{C,\text{sat}}}{\beta_{\min}}", font_size=42, color=YELLOW).next_to(eq1, DOWN, buff=0.5)
        self.play(Write(eq1))
        self.play(Write(eq2))
        self.wait(1.0)
