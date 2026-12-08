from manim import *

class BjtCharacteristicsDerivation(Scene):
    def construct(self):
        title = Text("BJT Common-Emitter Characteristics", font_size=34, color=BLUE_B).to_edge(UP)
        self.play(Write(title))

        eq1 = MathTex(r"I_C = \beta I_B, \quad I_E = (\beta + 1) I_B", font_size=42).shift(UP * 1.1)
        eq2 = MathTex(r"V_{CE} = V_{CC} - I_C R_C", font_size=42, color=YELLOW).next_to(eq1, DOWN, buff=0.5)
        self.play(Write(eq1))
        self.play(Write(eq2))
        self.wait(0.8)

        qpt = MathTex(r"\text{Q-Point: } (V_{CEQ}, I_{CQ}) \text{ on DC Load Line}", font_size=38, color=GREEN_B).shift(DOWN * 1.1)
        self.play(Write(qpt))
        self.wait(1.0)
