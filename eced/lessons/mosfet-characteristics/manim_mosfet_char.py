from manim import *

class MosfetCharacteristicsDerivation(Scene):
    def construct(self):
        title = Text("Enhancement NMOS Characteristics", font_size=34, color=BLUE_B).to_edge(UP)
        self.play(Write(title))

        triode = MathTex(r"\text{Triode: } I_D = k_n \left[(V_{GS} - V_{th})V_{DS} - \frac{1}{2}V_{DS}^2\right]", font_size=36).shift(UP * 1.1)
        pinch = MathTex(r"\text{Pinch-off: } V_{DS} = V_{GS} - V_{th}", font_size=38, color=YELLOW).next_to(triode, DOWN, buff=0.5)
        sat = MathTex(r"\text{Saturation: } I_D = \frac{1}{2} k_n (V_{GS} - V_{th})^2", font_size=40, color=GREEN_B).shift(DOWN * 1.1)

        self.play(Write(triode))
        self.play(Write(pinch))
        self.wait(0.6)
        self.play(Write(sat))
        self.wait(1.0)
