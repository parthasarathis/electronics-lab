from manim import *

class ZenerRegulatorDerivation(Scene):
    def construct(self):
        title = Text("Zener Shunt Voltage Regulator", font_size=34, color=BLUE_B).to_edge(UP)
        self.play(Write(title))

        eq1 = MathTex(r"I_s = \frac{V_{\text{in}} - V_Z}{R_s}, \quad I_L = \frac{V_Z}{R_L}", font_size=42).shift(UP * 1.1)
        eq2 = MathTex(r"I_Z = I_s - I_L \ge I_{Z,\min}", font_size=42, color=YELLOW).next_to(eq1, DOWN, buff=0.5)
        self.play(Write(eq1))
        self.play(Write(eq2))
        self.wait(0.8)

        pz = MathTex(r"P_Z = V_Z I_Z \le P_{Z,\max}", font_size=42, color=GREEN_B).shift(DOWN * 1.1)
        self.play(Write(pz))
        self.wait(1.0)
