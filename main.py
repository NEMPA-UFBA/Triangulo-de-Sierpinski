from manim import *
import numpy as np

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

""" A Ferramenta Teórica - Conteúdo Nulo.
Visual: O fractal está na tela. Um texto define sucintamente "Conteúdo Nulo": um conjunto que pode ser coberto por um número finito de retângulos cuja soma das áreas pode ser arbitrariamente pequena (menor que ε). Visualmente, uma grade de pequenos retângulos translúcidos cobre o fractal. A animação mostra a soma de suas áreas sendo calculada. Em seguida, uma grade com retângulos ainda menores é mostrada, e a soma das áreas é visivelmente menor. O processo se repete mais uma vez, com o texto "Σ Área(Rᵢ) < ε" e "ε → 0" aparecendo.
Texto/Fórmulas na Tela: "Definição: Conteúdo Nulo", Σ Área(Rᵢ) < ε. """
class Cena3(MovingCameraScene):
    def construct(self):
        triangulo_inicial = Triangle(fill_color=BLUE, fill_opacity=1, stroke_width=0).scale(3)
        triangulos_atuais = VGroup(triangulo_inicial, z_index=0)  # Começar com um VGroup
        
        # Construir o fractal de Sierpiński rapidamente
        for k in range(8):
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
            triangulos_atuais = novos_triangulos
        self.play(GrowFromEdge(triangulos_atuais.scale(0.9), UP))
        self.wait(1)
        self.play(triangulos_atuais.animate.shift(DOWN))
        text_conteudo_nulo = Text("Conteúdo Nulo", font_size=36).to_edge(UP)
        self.play(Write(text_conteudo_nulo))
        explicacao_texto = Paragraph(
            "Um conjunto que pode ser coberto por um número finito de retângulos\ncuja soma das áreas pode ser arbitrariamente pequenas (menor que ε).",
            font_size=24, alignment="center"
        ).next_to(text_conteudo_nulo, DOWN)
        self.play(Write(explicacao_texto))
        self.wait(5)
        self.play(Unwrite(explicacao_texto), Unwrite(text_conteudo_nulo))
        self.play(triangulos_atuais.animate.move_to(ORIGIN))
        self.wait(1)
        
        quadrado1 = Square(side_length=6, fill_color=YELLOW, fill_opacity=0.3, stroke_width=2)
        area_val = 1 * (6 ** 2)
        eps_val = MathTex(r"\varepsilon = ", f"{area_val}").to_edge(UR).scale(0.7).set_z_index(2)
        area_text = MathTex(r"\sum \text{Área}(R_i) < \varepsilon").to_edge(UP).scale(0.7).set_z_index(2)
        eps_to_zero = MathTex(r"\varepsilon \to 0").next_to(area_text, DOWN, buff=0).scale(0.7).set_z_index(2)
        bg_area = always_redraw(lambda: BackgroundRectangle(
            eps_val, buff=0.25, color=YELLOW, fill_opacity=0.25, stroke_width=2, stroke_opacity=1, stroke_color=WHITE, z_index=-1
        ).move_to(eps_val))
        # adicionar fundo antes do texto (fica por baixo)
        self.play(Write(area_text), Write(eps_to_zero))
        self.wait(0.5)
        self.play(Write(eps_val))
        self.play(FadeIn(bg_area))
        self.play(Create(quadrado1))
        self.wait(1)

        SIDE_LENGTH = 4
        self.play(quadrado1.animate.scale(SIDE_LENGTH/6).move_to(ORIGIN+LEFT*SIDE_LENGTH/2))
        quadrado2 = Square(side_length=SIDE_LENGTH, fill_color=YELLOW, fill_opacity=0.3, stroke_width=2).next_to(quadrado1, RIGHT, buff=0)
        self.play(Create(quadrado2))
        area_val = 2 * SIDE_LENGTH**2
        self.play(eps_val.animate.become(MathTex(r"\varepsilon = ", f"{area_val/4:.2f}").to_edge(UR).scale(0.7).set_z_index(2)))
        self.wait(1)
        self.play(Unwrite(quadrado1), Unwrite(quadrado2))
        self.wait(1)

        # organizar em linha dentro da cena
        def arrange_as_text_triangle(group: VGroup, center=ORIGIN, item_buff=0.3, row_buff=1.0):
             """Organiza os elementos de `group` em linhas com 1,2,3,... até esgotar.
             center: centro do conjunto final; item_buff: espaço horizontal entre itens;
             row_buff: espaço vertical entre linhas."""
             n = len(group)
             if n == 0:
                 return
            # calcula como serão distribuídos os itens em linhas: 1,2,3,...
             rows = []
             remaining = n
             next_row = 1
             while remaining > 0:
                 take = min(next_row, remaining)
                 rows.append(take)
                 remaining -= take
                 next_row += 1
 
             num_rows = len(rows)
             # largura aproximada de cada item (usa item individual se diferentes)
             widths = [m.get_width() for m in group]
             # posiciona itens por linha, centralizando cada linha em `center.x`
             idx = 0
             for r, count in enumerate(rows):
                 # y: linhas alinhadas verticalmente com o centro
                 y = center[1] + (num_rows - 1) / 2 * row_buff - r * row_buff
                 # calc largura total da linha considerando cada item
                 line_widths = widths[idx:idx+count]
                 total_line_width = sum(line_widths) + (count - 1) * item_buff
                 start_x = center[0] - total_line_width / 2
                 x = start_x
                 for i in range(count):
                     group[idx].move_to(np.array([x + line_widths[i] / 2, y, 0]))
                     # next x: advance by this item's width + buff
                     x += line_widths[i] + item_buff
                     idx += 1

         # Exemplo: 3 quadrados → 1 em cima, 2 embaixo
        n_squares = 3
        sq_size = 3
        area_val = n_squares * sq_size**2
        items = VGroup(*[Square(side_length=sq_size, fill_color=YELLOW, fill_opacity=0.25, stroke_width=2) for _ in range(n_squares)])
        arrange_as_text_triangle(items, center=ORIGIN, item_buff=0, row_buff=sq_size)
        self.play(eps_val.animate.become(MathTex(r"\varepsilon = ", f"{area_val/9:.2f}").to_edge(UR).scale(0.7).set_z_index(2)))
        self.play(Create(items))
        self.wait(1)
        self.play(Unwrite(items))
        self.wait(1)
        n_squares = 6
        sq_size = 2
        area_val = n_squares * sq_size**2
        items = VGroup(*[Square(side_length=sq_size, fill_color=YELLOW, fill_opacity=0.25, stroke_width=2) for _ in range(n_squares)])
        arrange_as_text_triangle(items, center=ORIGIN, item_buff=0, row_buff=sq_size)
        self.play(eps_val.animate.become(MathTex(r"\varepsilon = ", f"{area_val/36:.2f}").to_edge(UR).scale(0.7).set_z_index(2)))
        self.play(Create(items))
        self.wait(1)
        self.play(Unwrite(items))
        self.wait(1)
        n_squares = 21
        sq_size = 0.98
        area_val = n_squares * sq_size**2
        items = VGroup(*[Square(side_length=sq_size, fill_color=YELLOW, fill_opacity=0.25, stroke_width=2) for _ in range(n_squares)])
        arrange_as_text_triangle(items, center=ORIGIN + UP*0.3, item_buff=0, row_buff=sq_size)
        self.play(eps_val.animate.become(MathTex(r"\varepsilon = ", f"{area_val/81:.2f}").to_edge(UR).scale(0.7).set_z_index(2)))
        self.play(Create(items))
        self.wait(1)
        self.play(Unwrite(items))
        self.wait(1)
        n_squares = 136
        sq_size = 0.3
        area_val = n_squares * sq_size**2
        items = VGroup(*[Square(side_length=sq_size, fill_color=YELLOW, fill_opacity=0.25, stroke_width=1) for _ in range(n_squares)])
        self.play(eps_val.animate.become(MathTex(r"\varepsilon = ", f"{area_val/256:.2f}").to_edge(UR).scale(0.7).set_z_index(2)))
        arrange_as_text_triangle(items, center=ORIGIN + UP*0.2, item_buff=0, row_buff=sq_size)
        self.camera.frame.save_state()
         # animação de zoom para ver os quadrados pequenos
        self.play(Create(items))
        self.play(self.camera.frame.animate.scale(0.05).move_to(ORIGIN + RIGHT*1.1))
        self.wait(1)
        self.play(Unwrite(items))
        self.wait(1)
        n_squares = 1275
        sq_size = 0.09703201
        area_val = n_squares * sq_size**2
        items = VGroup(*[Square(side_length=sq_size, fill_color=YELLOW, fill_opacity=0.25, stroke_width=1) for _ in range(n_squares)])
        arrange_as_text_triangle(items, center=ORIGIN + UP*0.2, item_buff=0, row_buff=sq_size)
        self.play(eps_val.animate.become(MathTex(r"\varepsilon = ", f"{area_val/1024:.2f}").to_edge(UR).scale(0.7).set_z_index(2)))
        self.play(Create(items))
        self.wait(1)
        self.play(self.camera.frame.animate.restore())
        self.wait(1)
        # SIDE_LENGTH = 3
        
        """ self.wait(1)
        quadrado3 = Square(side_length=SIDE_LENGTH, fill_color=YELLOW, fill_opacity=0.3, stroke_width=2).next_to(quadrado1, UP, buff=0)
        self.play(Create(quadrado3)) """
        """ quadrado3 = Square(side_length=SIDE_LENGTH, fill_color=YELLOW, fill_opacity=0.3, stroke_width=1).next_to(triangulos_atuais, UP, buff=-SIDE_LENGTH+0.8)
        quadrado1 = Square(side_length=SIDE_LENGTH, fill_color=YELLOW, fill_opacity=0.3, stroke_width=1).next_to(quadrado3, LEFT+DOWN, buff=-SIDE_LENGTH/2-DOWN*1.5)
        quadrado2 = Square(side_length=SIDE_LENGTH, fill_color=YELLOW, fill_opacity=0.3, stroke_width=1).next_to(quadrado3, RIGHT+DOWN, buff=-SIDE_LENGTH/2-DOWN*1.5)
        self.play(Create(quadrado3),Create(quadrado2),Create(quadrado1))
        area_texto1 = MathTex(r"\sum \text{Área}(R_i) < \varepsilon").to_edge(UP)
        self.play(Write(area_texto1))
        self.wait(2) """
        
        