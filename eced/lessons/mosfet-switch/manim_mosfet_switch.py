from manim import *

class MosfetSwitchDerivation(Scene):
    def construct(self):
        title = Text("MOSFET Switch & Conduction Loss", font_size=34, color=BLUE_B).to_edge(UP)
        self.play(Write(title))

        eq1 = MathTex(r"P_{\text{cond}} = I_D^2 R_{DS(\text{on})} \cdot D", font_size=42).shift(UP * 1.0)
        eq2 = MathTex(r"V_{\text{flyback}} \text{ clamped by freewheeling diode}", font_size=36, color=YELLOW).next_to(eq1, DOWN, buff=0.5)
        self.play(Write(eq1))
        self.play(Write(eq2))
        self.wait(1.0)
