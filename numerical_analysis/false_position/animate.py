from manim import *
from manim.camera.moving_camera import MovingCamera

class animate(MovingCameraScene):

# - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - -

    def __init__(self, funcion, a, b, n=15, tol=0.0001, **kwargs):
        super().__init__(**kwargs)
        # Inicialización de los datos
        self.a = a
        self.f = funcion
        self.b = b
        self.n = n
        self.tol = tol
        self.i = 0

# - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - -

    def construct(self):
        # Reconstruccion de las variables
        a = self.a
        b = self.b
        n = self.n
        tol = self.tol
        i = self.i

        def f(x):
            return self.f(x)

        # Fórmula de Regla Falsa (corte de la secante con el eje x)
        def r(a, b):
            return b - f(b) * ((b - a) / (f(b) - f(a)))
        
# Configuracion de la escena
        inicial = self.a
        final = self.b

        # Valores máximos y mínimos en y para dimensionar la cámara
        x_vals = np.linspace(a, b, 1000)
        vmax, vmin = np.max(f(x_vals)), np.min(f(x_vals))
        
        # Configuración del plano
        plano = NumberPlane(
            x_range=[a-10, b+10, 1], y_range=[vmin-10, vmax+10, 1],
            x_length= b-a+20, y_length= vmax-vmin+20,
            background_line_style={"stroke_opacity": 0.4}
        ).add_coordinates()
        
        # Configuración de la cámara
        def calcular_frame(a_act, b_act):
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

        # Gráfica y puntos iniciales
        graph = plano.plot(f, x_range=[inicial-5, final+5], color=RED, stroke_opacity=0.3)
        punto_a = Dot(point=plano.c2p(a, f(a)), color=YELLOW)
        punto_b = Dot(point=plano.c2p(b, f(b)), color=YELLOW)

        # Labels fijos
        c_label = MathTex("Error: -").to_corner(UP+RIGHT).shift(LEFT*0.5)
        i_label = MathTex(f"Iteracion: 0").next_to(c_label, DOWN)

        # Factores de escala y posición
        height_factor = self.camera.frame.get_height() * 0.03
        width_factor = self.camera.frame.get_width() * 0.03

        # Updaters de la interfaz para que sigan a la cámara
        c_label.add_updater(lambda m: m.move_to(
            self.camera.frame.get_corner(UP + LEFT) + RIGHT * 3 * width_factor + DOWN * height_factor * 2
        ).set_height(height_factor))

        i_label.add_updater(lambda m: m.move_to(
            self.camera.frame.get_corner(UP + LEFT) + RIGHT * 3 * width_factor + DOWN * height_factor * 3.5
        ).set_height(height_factor))

# - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - -
        # Animacion inicial
        self.play(Create(plano), Create(graph), run_time=2)
        self.play(FadeIn(punto_a), FadeIn(punto_b))
        
        # CREAMOS LA SECANTE DINÁMICA
        secante = always_redraw(lambda: Line(punto_a.get_center(), punto_b.get_center(), color=YELLOW))
        self.play(Create(secante), run_time=1)

        # CREAMOS EL PUNTO BLANCO DEL EJE X DINÁMICO
        def obtener_cruce_x():
            # p2c convierte las coordenadas de la pantalla a valores matemáticos (x, y)
            p_a = plano.p2c(punto_a.get_center())
            p_b = plano.p2c(punto_b.get_center())
            x_a, y_a = p_a[0], p_a[1]
            x_b, y_b = p_b[0], p_b[1]
            
            # Calculamos la raíz actual usando la regla falsa con las posiciones en tiempo real
            if y_b - y_a == 0:  # Evitar división por cero
                c_actual = x_a
            else:
                c_actual = x_b - y_b * ((x_b - x_a) / (y_b - y_a))
                
            # Retornamos el punto en coordenadas de pantalla (c2p) sobre el eje X (y=0)
            return plano.c2p(c_actual, 0)

        punto_raiz_x = always_redraw(lambda: Dot(point=obtener_cruce_x(), color=WHITE))
        self.play(FadeIn(punto_raiz_x), run_time=0.5)
        
        self.wait(1)
        self.play(Write(c_label), Write(i_label))
        
        error = 100  # Forzamos entrada al bucle

# - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - -
        # Algoritmo Visual de Regla Falsa
        while (error > tol) and i < n:
            c = r(a, b)

            # 1. Proyectar una línea punteada desde el eje X hasta la curva f(c)
            proyeccion = DashedLine(plano.c2p(c, 0), plano.c2p(c, f(c)), color=WHITE)
            self.play(Create(proyeccion), run_time=0.8)

            # 2. Colocar el nuevo punto en la curva y su etiqueta
            punto_c_curva = Dot(point=plano.c2p(c, f(c)), color=WHITE)
            c_point_label = MathTex(f"({c:.3f}, {f(c):.3f})").next_to(punto_c_curva, UP)
            c_point_label.set_height(height_factor * 1.5)
            self.play(FadeIn(punto_c_curva), Write(c_point_label), run_time=0.8)

            self.wait(1)

            # Actualizar y decidir qué extremo se mueve basándose en el cambio de signo
            if (f(a) * f(c) < 0):
                nuevo_b = c
                error = abs((nuevo_b - b) / nuevo_b) * 100 if nuevo_b != 0 else 100
                
                tracker_b = ValueTracker(b)
                punto_b.add_updater(lambda m: m.move_to(plano.c2p(tracker_b.get_value(), f(tracker_b.get_value()))))
                
                # 🟢 Mover el punto B y limpiar líneas guía 
                # (La secante y el punto_raiz_x se actualizan solos, no se borran)
                self.play(
                    tracker_b.animate.set_value(nuevo_b),
                    FadeOut(proyeccion), FadeOut(c_point_label), FadeOut(punto_c_curva),
                    run_time=1.5
                )
                punto_b.clear_updaters()
                b = nuevo_b
            else:
                nuevo_a = c
                error = abs((nuevo_a - a) / nuevo_a) * 100 if nuevo_a != 0 else 100
                
                tracker_a = ValueTracker(a)
                punto_a.add_updater(lambda m: m.move_to(plano.c2p(tracker_a.get_value(), f(tracker_a.get_value()))))
                
                # Mover el punto A y limpiar líneas guía
                self.play(
                    tracker_a.animate.set_value(nuevo_a),
                    FadeOut(proyeccion), FadeOut(c_point_label), FadeOut(punto_c_curva),
                    run_time=1.5
                )
                punto_a.clear_updaters()
                a = nuevo_a

            # Preparar e intercambiar etiquetas de Iteración y Error
            nuevo_c_label = MathTex(f"Error: {error:.2f}\%")
            nuevo_i_label = MathTex(f"Iteracion: {i+1}").next_to(nuevo_c_label, DOWN)

            nuevo_c_label.add_updater(lambda m: m.move_to(
                self.camera.frame.get_corner(UP + LEFT) + RIGHT * 3 * width_factor + DOWN * height_factor * 2
            ).set_height(height_factor))

            nuevo_i_label.add_updater(lambda m: m.move_to(
                self.camera.frame.get_corner(UP + LEFT) + RIGHT * 3 * width_factor + DOWN * height_factor * 3.5
            ).set_height(height_factor))

            self.play(
                ReplacementTransform(c_label, nuevo_c_label),
                ReplacementTransform(i_label, nuevo_i_label),
                run_time=0.5
            )

            # Actualizar referencias a las etiquetas
            c_label = nuevo_c_label
            i_label = nuevo_i_label
            
            i += 1

        self.wait(3)