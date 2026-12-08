from manim import *

class MeshAnalysisDerivation(Scene):
    def construct(self):
        title = Text("Mesh Analysis (2-Loop KVL)", font_size=34, color=BLUE_B).to_edge(UP)
        self.play(Write(title))

        eq1 = MathTex(r"V_{s1} - I_1 R_1 - (I_1 - I_2) R_3 = 0", font_size=38).shift(UP * 1.0)
        eq2 = MathTex(r"-(I_2 - I_1) R_3 - I_2 R_2 - V_{s2} = 0", font_size=38).next_to(eq1, DOWN, buff=0.5)
        self.play(Write(eq1))
        self.play(Write(eq2))
        self.wait(0.8)

        mat = MathTex(
            r"\begin{bmatrix} R_1 + R_3 & -R_3 \\ -R_3 & R_2 + R_3 \end{bmatrix}"
            r"\begin{bmatrix} I_1 \\ I_2 \end{bmatrix}"
            r"=",
            r"\begin{bmatrix} V_{s1} \\ -V_{s2} \end{bmatrix}",
            font_size=40,
            color=YELLOW,
        ).shift(DOWN * 1.1)
        self.play(Write(mat))
        self.wait(1.0)
