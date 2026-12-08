from manim import *

class NodeAnalysisDerivation(Scene):
    def construct(self):
        title = Text("Nodal Analysis (2-Node KCL)", font_size=34, color=BLUE_B).to_edge(UP)
        self.play(Write(title))

        eq1 = MathTex(r"\frac{V_1 - V_s}{R_1} + \frac{V_1}{R_2} + \frac{V_1 - V_2}{R_3} = 0", font_size=38).shift(UP * 1.0)
        eq2 = MathTex(r"\frac{V_2 - V_1}{R_3} + \frac{V_2}{R_4} = I_s", font_size=38).next_to(eq1, DOWN, buff=0.5)
        self.play(Write(eq1))
        self.play(Write(eq2))
        self.wait(0.8)

        mat = MathTex(
            r"\begin{bmatrix} G_{11} & -G_{12} \\ -G_{21} & G_{22} \end{bmatrix}"
            r"\begin{bmatrix} V_1 \\ V_2 \end{bmatrix}"
            r"=",
            r"\begin{bmatrix} V_s/R_1 \\ I_s \end{bmatrix}",
            font_size=40,
            color=YELLOW,
        ).shift(DOWN * 1.1)
        self.play(Write(mat))
        self.wait(1.0)
