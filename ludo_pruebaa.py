try:
    from kivy.app import App
    from kivy.uix.screenmanager import ScreenManager, Screen
    from kivy.uix.boxlayout import BoxLayout
    from kivy.uix.floatlayout import FloatLayout
    from kivy.uix.image import Image
    from kivy.uix.button import Button
    from kivy.uix.label import Label
    from kivy.uix.textinput import TextInput
    from kivy.uix.spinner import Spinner
    from kivy.clock import Clock
except ImportError:
    print("""
Error: No se pudo importar Kivy. Por favor, instale las dependencias necesarias ejecutando:

python -m pip install --upgrade pip wheel setuptools
python -m pip install docutils pygments pypiwin32 kivy-deps.angle
python -m pip install kivy-deps.glew
python -m pip install kivy-deps.gstreamer
python -m pip install kivy
""")
    import sys
    sys.exit(1)

import random

# 🔹 Config tablero
TABLERO_ANCHO = 768
TABLERO_ALTO = 768
CASILLAS = 15
TAM_CASILLA_X = TABLERO_ANCHO // CASILLAS
TAM_CASILLA_Y = TABLERO_ALTO // CASILLAS

def coord(fila, col):
    x1 = col * TAM_CASILLA_X
    y1 = fila * TAM_CASILLA_Y
    cx = x1 + TAM_CASILLA_X // 2
    cy = y1 + TAM_CASILLA_Y // 2
    return {"fila": fila, "col": col, "cx": cx, "cy": cy}

COLORES = ["Rojo", "Verde", "Azul", "Amarillo"]
TURN_TIME = 90  # segundos

# 🔹 Recorrido del tablero (simplificado 52 casillas)
recorrido = []
for i in range(15):  # fila 0, izquierda a derecha
    recorrido.append(coord(0, i))
for i in range(1, 15):  # columna 14, arriba a abajo
    recorrido.append(coord(i, 14))
for i in range(13, -1, -1):  # fila 14, derecha a izquierda
    recorrido.append(coord(14, i))
for i in range(13, 0, -1):  # columna 0, abajo a arriba
    recorrido.append(coord(i, 0))

class MenuScreen(Screen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        layout = BoxLayout(orientation="vertical", padding=20, spacing=20)
        layout.add_widget(Label(text="🎲 LUDO 🎲", font_size=40))
        layout.add_widget(Label(text="Selecciona cantidad de jugadores:"))
        for n in [2, 3, 4]:
            btn = Button(text=f"{n} jugadores", size_hint=(1, 0.2))
            btn.bind(on_press=lambda inst, n=n: self.seleccionar_jugadores(n))
            layout.add_widget(btn)
        self.add_widget(layout)

    def seleccionar_jugadores(self, n):
        self.manager.num_jugadores = n
        self.manager.current = "config"

class ConfigScreen(Screen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.layout = BoxLayout(orientation="vertical", padding=20, spacing=20)
        self.add_widget(self.layout)

    def on_pre_enter(self):
        self.layout.clear_widgets()
        self.layout.add_widget(Label(text="Configuración de jugadores", font_size=30))
        self.entradas = []
        for i in range(self.manager.num_jugadores):
            box = BoxLayout(orientation="horizontal", size_hint=(1, 0.2), spacing=10)
            nombre = TextInput(hint_text=f"Nombre jugador {i+1}")
            color = Spinner(text="Elige color", values=COLORES)
            box.add_widget(nombre)
            box.add_widget(color)
            self.layout.add_widget(box)
            self.entradas.append((nombre, color))
        btn = Button(text="Comenzar partida", size_hint=(1, 0.2))
        btn.bind(on_press=self.iniciar_juego)
        self.layout.add_widget(btn)

    def iniciar_juego(self, instance):
        jugadores = []
        usados = []
        for nombre, color in self.entradas:
            col = color.text if color.text != "Elige color" else random.choice([c for c in COLORES if c not in usados])
            usados.append(col)
            jugadores.append({"nombre": nombre.text if nombre.text else "Jugador", "color": col})
        self.manager.jugadores = jugadores
        self.manager.current = "game"

class GameScreen(Screen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.layout = FloatLayout()
        self.add_widget(self.layout)

    def on_pre_enter(self):
        self.layout.clear_widgets()
        # Fondo tablero
        tablero = Image(source="li0gjdxq.png", allow_stretch=True, keep_ratio=False,
                        size_hint=(None, None), size=(TABLERO_ANCHO, TABLERO_ALTO), pos=(0, 0))
        self.layout.add_widget(tablero)

        # Fichas y posiciones
        self.fichas = {}
        self.posiciones = {}
        start_y = 700
        for jugador in self.manager.jugadores:
            color = jugador["color"]
            self.fichas[color] = []
            self.posiciones[color] = [-1, -1, -1, -1]  # -1 = en casa
            for i in range(4):
                ficha = Label(text="🔴", font_size=40, size_hint=(None, None), size=(50, 50),
                              pos=(50 + i * 55, start_y))
                self.layout.add_widget(ficha)
                self.fichas[color].append(ficha)

        # Dado
        self.resultado = Label(text="Tira el dado", size_hint=(0.3, 0.1), pos_hint={"x":0.35, "y":0.9})
        self.layout.add_widget(self.resultado)
        self.boton_dado = Button(text="🎲 Tirar dado", size_hint=(0.3, 0.1), pos_hint={"x":0.35,"y":0.8})
        self.boton_dado.bind(on_press=self.tirar_dado)
        self.layout.add_widget(self.boton_dado)

        # Turno
        self.turno_idx = 0
        self.label_turno = Label(text=f"Turno: {self.manager.jugadores[0]['nombre']}",
                                 size_hint=(0.3,0.1), pos_hint={"x":0.35,"y":0.7})
        self.layout.add_widget(self.label_turno)

        # Temporizador
        self.tiempo_restante = TURN_TIME
        self.label_timer = Label(text=f"Tiempo: {self.tiempo_restante}", size_hint=(0.2,0.1),
                                 pos_hint={"x":0.7,"y":0.9})
        self.layout.add_widget(self.label_timer)
        Clock.schedule_interval(self.actualizar_tiempo, 1)

    def actualizar_tiempo(self, dt):
        self.tiempo_restante -= 1
        self.label_timer.text = f"Tiempo: {self.tiempo_restante}"
        if self.tiempo_restante <= 0:
            self.mover_ficha_aleatoria()
            self.siguiente_turno()

    def tirar_dado(self, instance):
        numero = random.randint(1,6)
        self.resultado.text = f"Resultado: {numero}"
        self.mover_ficha_aleatoria(numero)
        self.siguiente_turno()

    def mover_ficha(self, color, ficha_idx, pasos):
        pos_actual = self.posiciones[color][ficha_idx]
        if pos_actual == -1 and pasos == 6:
            pos_actual = 0
        elif pos_actual >= 0:
            pos_actual += pasos
            if pos_actual >= len(recorrido):
                pos_actual = len(recorrido) - 1
        self.posiciones[color][ficha_idx] = pos_actual
        # Actualizar posición visual
        cx = recorrido[pos_actual]["cx"]
        cy = recorrido[pos_actual]["cy"]
        self.fichas[color][ficha_idx].pos = (cx - 25, cy - 25)

    def mover_ficha_aleatoria(self, pasos=None):
        color = self.manager.jugadores[self.turno_idx]["color"]
        ficha_idx = random.randint(0,3)
        if pasos is None:
            pasos = random.randint(1,6)
        self.mover_ficha(color, ficha_idx, pasos)
        self.resultado.text = f"{color} avanzó {pasos} pasos"

    def siguiente_turno(self):
        self.turno_idx = (self.turno_idx + 1) % len(self.manager.jugadores)
        siguiente = self.manager.jugadores[self.turno_idx]["nombre"]
        self.label_turno.text = f"Turno: {siguiente}"
        self.tiempo_restante = TURN_TIME

class LudoApp(App):
    def build(self):
        sm = ScreenManager()
        sm.add_widget(MenuScreen(name="menu"))
        sm.add_widget(ConfigScreen(name="config"))
        sm.add_widget(GameScreen(name="game"))
        sm.num_jugadores = 0
        sm.jugadores = []
        return sm

if __name__ == "__main__":
    LudoApp().run()
