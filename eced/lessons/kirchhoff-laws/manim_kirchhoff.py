from manim import *

class KirchhoffLawsDerivation(Scene):
    def construct(self):
        title = Text("Kirchhoff's Current & Voltage Laws", font_size=34, color=BLUE_B).to_edge(UP)
        self.play(Write(title))

        kcl = MathTex(r"\text{KCL: }\sum I_{\text{in}} = \sum I_{\text{out}}", font_size=44).shift(UP * 1.2)
        kcl_ex = MathTex(r"I_1 + I_2 - I_3 = 0", font_size=40, color=YELLOW).next_to(kcl, DOWN, buff=0.4)
        self.play(Write(kcl))
        self.play(Write(kcl_ex))
        self.wait(0.8)

        kvl = MathTex(r"\text{KVL: }\sum_{\text{loop}} V_k = 0", font_size=44).shift(DOWN * 0.4)
        kvl_ex = MathTex(r"+V_s - I R_1 - I R_2 = 0", font_size=40, color=GREEN_B).next_to(kvl, DOWN, buff=0.4)
        self.play(Write(kvl))
        self.play(Write(kvl_ex))
        self.wait(1.0)
