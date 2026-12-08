from manim import *

class OptoDevicesDerivation(Scene):
    def construct(self):
        title = Text("Optoelectronic Devices (LED & Photodiode)", font_size=32, color=BLUE_B).to_edge(UP)
        self.play(Write(title))

        eq1 = MathTex(r"E_{\text{photon}} = \frac{h c}{\lambda} \ge E_g", font_size=44).shift(UP * 1.0)
        eq2 = MathTex(r"I_{\text{photo}} \propto E_e \text{ (irradiance)}", font_size=40, color=YELLOW).next_to(eq1, DOWN, buff=0.5)
        self.play(Write(eq1))
        self.play(Write(eq2))
        self.wait(1.0)
