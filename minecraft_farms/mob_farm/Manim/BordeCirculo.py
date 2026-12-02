from manim import *

# 1. Cambiamos Scene por MovingCameraScene
class BordeCirculo(MovingCameraScene): 
    def construct(self):
        n = 10
        
        a = -n
        b = n
        vmin = -n*1.2
        vmax = n*1.2
        
        margen = n*1.2
        
        plano = NumberPlane(
            x_range=[a - margen, b + margen, 1], 
            y_range=[vmin - margen, vmax + margen, 1],
            x_length=(b - a) + (margen * 2), 
            y_length=(vmax - vmin) + (margen * 2),
            background_line_style={"stroke_opacity": 0.4}
        ).add_coordinates()
        
        # Ahora sí, Manim reconoce el frame de la cámara y se alejará correctamente
        self.camera.frame.set_width(plano.width*0.5)
        self.camera.frame.set_height(plano.height*0.5)
        
        borde_circulo = VGroup()
        
        for x in range(-n, n + 1):
            for y in range(-n, n + 1):
                distancia = (x**2 + y**2)**0.5
                
                if n - 0.5 <= distancia < n + 0.5:
                    bloque = Square(side_length=1) 
                    bloque.set_fill(BLUE_C, opacity=0.3)
                    bloque.set_stroke(WHITE, width=2)
                    
                    bloque.move_to(plano.c2p(x, y)) 
                    
                    borde_circulo.add(bloque)
# - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - 
# Puntos
        punto_a = Dot(point=plano.c2p(0, 0), color=YELLOW)
        punto_b = Dot(point=plano.c2p(-1.5, -1.5), color=YELLOW)
        punto_c = Dot(point=plano.c2p(0, 9), color=YELLOW)

# Vectores
        vector_a_b = Arrow(start=punto_a.get_center(), 
                       end=punto_b.get_center(), 
                       color=BLUE, 
                       buff=0)
        
        vector_a_c = Arrow(start=punto_a.get_center(), 
                       end=punto_c.get_center(), 
                       color=RED, 
                       buff=0)
        
        # Braces
        brace_a_b = BraceBetweenPoints(punto_a.get_center(),punto_b.get_center(),color=WHITE)
        brace_a_c = BraceBetweenPoints(punto_a.get_center(),punto_c.get_center(),color=WHITE)  

        # Labels
        magnitud_brace_a_b = brace_a_b.get_tex("R_{min}")
        magnitud_brace_a_c = brace_a_c.get_tex("R_{max}")
        pms=MathTex("P_{ms}").next_to(punto_b,DOWN)
        pMs=MathTex("P_{Ms}").next_to(punto_c)
        o=MathTex("P_{o}").next_to(punto_a,RIGHT)
# - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - 
# Animaciones
        self.play(Create(plano), run_time=2)
        self.play(DrawBorderThenFill(borde_circulo), run_time=3)
        self.wait(2)

        self.play(Create(punto_a), Create(punto_b), Create(punto_c))
        self.play(Write(pms),Write(pMs),Write(o))
        self.wait(2)

        self.play(Create(vector_a_b),Create(vector_a_c))
        self.wait(2)

        self.play(GrowFromCenter(brace_a_b), GrowFromCenter(brace_a_c))
        self.wait(2)

        self.play(Write(magnitud_brace_a_b),Write(magnitud_brace_a_c))
        self.wait(2)

        self.play(FadeOut(magnitud_brace_a_b),
                  FadeOut(magnitud_brace_a_c),
                  FadeOut(brace_a_b),
                  FadeOut(brace_a_c))
        self.wait(2)