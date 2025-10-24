from manim import *

""" A Construção Iterativa e a Área que Some.
Visual: Começa com um triângulo equilátero preenchido (T₀). Um texto "Área = A₀" aparece. Na primeira iteração, o triângulo central é removido, restando 3 triângulos menores. O texto da área se atualiza para "A₁ = (3/4)A₀". O processo se repete de forma acelerada por mais 4 ou 5 iterações, mostrando o fractal se formando. A cada passo, a fórmula da área (Aₖ = (3/4)ᵏ A₀) é atualizada. Ao final, a animação mostra a fórmula do limite: "lim (k→∞) Aₖ = 0".
Texto/Fórmulas na Tela: A₀, A₁ = (3/4)A₀, Aₖ = (3/4)ᵏ A₀, lim (k→∞) Aₖ = 0. """

class Cena1(Scene):
    def construct(self):
        # Configurações iniciais
        area_texto = MathTex(r"\text{Área} = A_0").to_edge(LEFT)
        
        construc_text = Text("Construção do Triângulo de Sierpinski")
        self.play(Write(construc_text))
        
        self.wait(1)
        self.play(Unwrite(construc_text))
        
        triângulo_inicial = Triangle(fill_color=BLUE, fill_opacity=1, stroke_width=0).scale(3)
        area_texto = MathTex(r"\text{Área} = A_0").to_edge(LEFT)
        
        self.play(FadeIn(triângulo_inicial), Write(area_texto))
        self.wait(1)

        # Iterações para remover triângulos centrais
        k = 0
        triangulos_atuais = VGroup(triângulo_inicial)  # Começar com um VGroup
        mostradoAK = False
        while k < 8:
            k += 1
            novos_triangulos = VGroup()
            triangulos_removidos = VGroup()
            if k  <= 5:
                area_atual = MathTex(f"A_{{{k}}} = \\left(\\frac{{3}}{{4}}\\right)^{{{k}}} A_0").to_edge(LEFT)
                self.play(Transform(area_texto, area_atual))
            elif not mostradoAK:
                mostradoAK = True
                # Mostrar a fórmula geral da área
                area_geral = MathTex(f"A_k = \\left(\\frac{{3}}{{4}}\\right)^k A_0").to_edge(LEFT)
                # area_geral = MathTex(r"\lim_{k \to \infty} = \\left(\\frac{{3}}{{4}}\\right)^k A_0").to_edge(DOWN + LEFT)
                limite_texto = MathTex(r"\lim_{k \to \infty} A_k = 0").next_to(area_geral, DOWN).to_edge(LEFT)
                self.play(Transform(area_texto, area_geral))
                self.wait(0.5)
                self.play(Write(limite_texto))
                self.wait(0.5)

            for triângulo in triangulos_atuais:
                pontos = triângulo.get_vertices()
                # Calcular os pontos médios
                p01 = (pontos[0] + pontos[1]) / 2
                p12 = (pontos[1] + pontos[2]) / 2
                p20 = (pontos[2] + pontos[0]) / 2
                
                # Triângulo central a ser removido
                triângulo_central = Polygon(p01, p12, p20, fill_color=RED, fill_opacity=1, stroke_width=0)
                triangulos_removidos.add(triângulo_central)
                
                # Três novos triângulos menores
                t1 = Polygon(pontos[0], p01, p20, fill_color=BLUE, fill_opacity=1, stroke_width=0)
                t2 = Polygon(pontos[1], p12, p01, fill_color=BLUE, fill_opacity=1, stroke_width=0)
                t3 = Polygon(pontos[2], p20, p12, fill_color=BLUE, fill_opacity=1, stroke_width=0)
                novos_triangulos.add(t1, t2, t3)
            
            # Mostrar os triângulos centrais em vermelho
            self.play(FadeIn(triangulos_removidos), run_time=0.5)
            self.wait(0.5)
            
            # Remover os triângulos antigos e centrais, adicionar os novos
            self.play(
                FadeIn(novos_triangulos),
                FadeOut(triangulos_atuais),
                FadeOut(triangulos_removidos),
                run_time=0.5
            )
            
            triangulos_atuais = novos_triangulos  # Atualizar para a próxima iteração
            
            self.wait(0.5)
                # Mostrar o limite da área
        """ limite_texto = MathTex(r"\lim_{k \to \infty} A_k = 0").to_edge(LEFT)
        self.play(Transform(area_texto, limite_texto))
        self.wait(2)
 """
""" O Desafio do Cálculo Instrumental.
Visual: A tela mostra a integral a ser calculada: ∬ₛ 1 dA. O fractal de Sierpiński (S) está centralizado. Duas linhas tracejadas (uma vertical, outra horizontal) tentam "varrer" a área, como no Teorema de Fubini. As linhas passam por vãos e seções descontínuas do fractal, piscando em vermelho para indicar dificuldade. Um texto aparece: "Limites de integração são indefinidos ou infinitos! Fubini não é prático aqui."
Texto/Fórmulas na Tela: ∬ₛ 1 dA = ?, ∫?^? ∫?^? 1 dy dx, "Limites de integração indefinidos!". """

class Cena2(Scene):
    def construct(self):
        # Configurações iniciais
        integral_texto = MathTex(r"\iint_{S} 1 \, dA")
        self.play(Write(integral_texto))
        self.wait(2)
        self.play(integral_texto.animate.shift(UP*3.4).scale(0.8))
        print(UP*10)
        self.wait(1)
        # Mostrar o fractal de Sierpiński
        triangulo_inicial = Triangle(fill_color=BLUE, fill_opacity=1, stroke_width=0).scale(3)
        triangulos_atuais = VGroup(triangulo_inicial, z_index=0)  # Começar com um VGroup
        self.add(triangulos_atuais)
        # self.wait(1)
        # Construir o fractal de Sierpiński rapidamente
        for k in range(2):
            novos_triangulos = VGroup()
            for triângulo in triangulos_atuais:
                pontos = triângulo.get_vertices()
                p01 = (pontos[0] + pontos[1]) / 2
                p12 = (pontos[1] + pontos[2]) / 2
                p20 = (pontos[2] + pontos[0]) / 2
                
                t1 = Polygon(pontos[0], p01, p20, fill_color=BLUE, fill_opacity=1, stroke_width=0)
                t2 = Polygon(pontos[1], p12, p01, fill_color=BLUE, fill_opacity=1, stroke_width=0)
                t3 = Polygon(pontos[2], p20, p12, fill_color=BLUE, fill_opacity=1, stroke_width=0)
                novos_triangulos.add(t1, t2, t3)
            self.play(
                FadeIn(novos_triangulos),
                FadeOut(triangulos_atuais),
                run_time=0.5
            )
            triangulos_atuais = novos_triangulos
            self.wait(0.2)
        self.wait(1)
        # Mostrar linhas tracejadas
        linha_vertical = Polygon(
            UP * 4, RIGHT * 0.01,
            DOWN * 4, LEFT * 0.01,
            fill_opacity=0, stroke_width=0
        ).next_to(triangulos_atuais, LEFT)
        linha_vertical_copy = DashedLine(UP * 4, DOWN * 5, color=YELLOW).move_to(linha_vertical)
        linha_horizontal = Polygon(
            LEFT * 8, UP * 0.01,
            RIGHT * 8, DOWN * 0.01,
            fill_opacity=0, stroke_width=0
        ).next_to(triangulos_atuais, UP)
        linha_horizontal_copy = DashedLine(LEFT * 8, RIGHT * 8, color=YELLOW).move_to(linha_horizontal)
        self.play(Create(linha_vertical_copy), Create(linha_horizontal_copy))
        # self.add(linha_vertical)
        self.wait(1)
        # Animação de piscada em vermelho
        def intersection_updater():
            inters = VGroup()
            for triangulo in triangulos_atuais:
                inters.add(Intersection(linha_vertical, triangulo, color=RED, fill_opacity=1, z_index=2))
                inters.add(Intersection(linha_horizontal, triangulo, color=RED, fill_opacity=1, z_index=2))
            return inters
        intersect = always_redraw(intersection_updater)
        # Atualizar as linhas
        self.add(intersect)
        # linha_horizontal.add_updater(intersection_updater)
        # Mostrar texto sobre limites de integração
        self.play(
            linha_vertical.animate.shift(RIGHT * 6),
            linha_vertical_copy.animate.shift(RIGHT * 6),
            linha_horizontal.animate.shift(DOWN * 5),
            linha_horizontal_copy.animate.shift(DOWN * 5),
            run_time=5, rate_func=linear)
        # self.remove(integral_texto, triangulos_atuais)
        aviso_texto = Paragraph("Limites de integração são indefinidos ou infinitos!\nFubini não é prático aqui.", font_size=36, alignment="center").to_edge(DOWN)
        self.play(Write(aviso_texto))
        self.wait(1)
        