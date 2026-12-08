from manim import *

class TransistorBiasDerivation(Scene):
    def construct(self):
        title = Text("Voltage-Divider Bias Stability", font_size=34, color=BLUE_B).to_edge(UP)
        self.play(Write(title))

        eq1 = MathTex(r"V_{TH} = V_{CC}\frac{R_2}{R_1 + R_2}, \quad R_{TH} = R_1 \parallel R_2", font_size=38).shift(UP * 1.0)
        eq2 = MathTex(r"I_C \approx \frac{V_{TH} - V_{BE}}{R_E + R_{TH}/\beta} \approx \frac{V_{TH} - V_{BE}}{R_E}", font_size=38, color=YELLOW).next_to(eq1, DOWN, buff=0.5)
        self.play(Write(eq1))
        self.play(Write(eq2))
        self.wait(1.0)
