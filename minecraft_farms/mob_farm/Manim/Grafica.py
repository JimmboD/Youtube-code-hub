from manim import *

class Grafica(MovingCameraScene):
    def construct(self):
# - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - -

    # Sección de modificaciones recomendadas para el usuario 
        a, b = 0, 8  
        
        def f(x):
            return (10/8)*x

# - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - -
# Configuracion de la escena

# Constantes para las gráficas
        inicial=a
        final=b

        # Valores máximos y mínimos en y
        x = np.linspace(a, b, 1000)
        vmax, vmin = np.max(f(x)), np.min(f(x))

        # Configuración del plano
        plano = NumberPlane(
            x_range=[a-10, b+10, 1], y_range=[vmin-10, vmax+10, 1],
            x_length= b-a+20, y_length= vmax-vmin+20,
            background_line_style={"stroke_opacity": 0.4}
        ).add_coordinates()
# - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - -
        # Puntos
        graph = plano.plot(f, x_range=[inicial-5, final+5], color=RED, stroke_opacity=1)
        punto_a = Dot(point=plano.c2p(0, 0), color=YELLOW)
        punto_b = Dot(point=plano.c2p(1, 10), color=YELLOW)
        punto_c = Dot(point=plano.c2p(8, 10), color=YELLOW)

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
        pms=MathTex("P_{ms}").next_to(punto_b,UP)
        pMs=MathTex("P_{Ms}").next_to(punto_c)
        o=MathTex("P_{o}").next_to(punto_a,DOWN)

# - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - -
        # Configuración de la cámara
        def calcular_frame(a_act, b_act):
            
            # Cálculo del centro y dimensiones del frame
            c_x = (a_act + b_act) / 2
            c_y = (vmax + vmin) / 2
            
            dist_x = abs(b_act - a_act)
            dist_y = abs(vmax - vmin)
            
            ancho = max(dist_x, dist_y * (16/9)) * 1.2
            
            posicion_camara = plano.c2p(c_x, c_y)
            return posicion_camara, ancho
        
        # Encuadre inicial
        pos_ini, ancho_ini = calcular_frame(a, b)
        self.camera.frame.move_to(pos_ini).set_width(ancho_ini)

        # Plano
        graph = plano.plot(f, x_range=[inicial-5, final+5], color=RED, stroke_opacity=0.3)

# - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - -
        # Animacion
        self.play(Create(plano), run_time=2)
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