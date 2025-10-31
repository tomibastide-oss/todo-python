#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
LUDO Game - Matching Image Aesthetic
A complete LUDO game matching the exact aesthetic from the reference image

Comentarios agregados para explicar cada parte del código:
- Este archivo implementa un juego completo de Ludo con interfaz gráfica usando Tkinter.
- Incluye funcionalidades como animaciones, sonidos, temas visuales, IA para jugadores, y guardado/carga de partidas.
"""

# Importaciones necesarias para el juego:
# - tkinter: Para la interfaz gráfica de usuario (GUI).
# - PIL (Pillow): Para manejar imágenes (avatares, temas).
# - json: Para guardar/cargar configuraciones y estados del juego.
# - os: Para operaciones con archivos y directorios.
# - random: Para generar números aleatorios (dado).
# - winsound: Para reproducir sonidos en Windows.
# - threading: Para manejar hilos (aunque no se usa mucho aquí).

import tkinter as tk
from tkinter import ttk, messagebox, filedialog, colorchooser
import random
from PIL import Image, ImageTk, ImageDraw
import json
import os
from threading import Thread
import winsound
import math
import requests
SOUND_ENABLED = True  # Assuming winsound is always available

# Constantes del juego basadas en la imagen de referencia:
# - BOARD_SIZE: Tamaño del tablero en píxeles (600x600).
# - CELL_SIZE: Tamaño de cada celda en píxeles (40x40).
# - GRID_SIZE: Número de celdas en el tablero (15x15).
# - ANIMATION_DELAY: Retraso en milisegundos para cada frame de animación (puede cambiarse en config).

# Game constants based on the image
BOARD_SIZE = 600  # Board display size
CELL_SIZE = 40    # Each cell size for positioning
GRID_SIZE = 15    # 15x15 grid
ANIMATION_DELAY = 12  # milliseconds per animation frame
# nota: El valor puede sobrescribirse desde la configuración (animation_fast)


 
# Colores que coinciden con la imagen de referencia:
# - Define colores para jugadores, fondo, texto, etc.

# Colors matching the image
COLORS = {
    'RED': '#DC3545',
    'GREEN': '#28A745',
    'YELLOW': '#FFC107',
    'BLUE': '#007BFF',
    'WHITE': '#FFFFFF',
    'BLACK': '#000000',
    'BG_DARK': '#2C3E50',
    'BG_LIGHT': '#34495E'
}


# Paletas de colores por tema
THEME_COLORS = {
    'classic': COLORS,

    'wood': {
        **COLORS,
        'BG_DARK': '#6e4b1f', 'BG_LIGHT': '#bfa06a', 'WHITE': '#f5ecd7', 'BLACK': '#3e2a13',
        'RED': '#a94442', 'GREEN': '#5cb85c', 'YELLOW': '#f0ad4e', 'BLUE': '#337ab7'
    },
    'neon': {
        **COLORS,
        'BG_DARK': '#181c2b', 'BG_LIGHT': '#232946', 'WHITE': '#e7eaf6', 'BLACK': '#121629',
        'RED': '#ff2e63', 'GREEN': '#08d9d6', 'YELLOW': '#f9f871', 'BLUE': '#3a86ff'
    },
    'minimal': {
        **COLORS,
        'BG_DARK': '#222', 'BG_LIGHT': '#eee', 'WHITE': '#fff', 'BLACK': '#000',
        'RED': '#e63946', 'GREEN': '#a7c957', 'YELLOW': '#f1faee', 'BLUE': '#457b9d'
    }
    ,
    'halloween': {
        **COLORS,
        'BG_DARK': '#1a1a1a', 'BG_LIGHT': '#2d2d2d', 'WHITE': '#f7f7f7', 'BLACK': '#000',
        'RED': '#ff6f00', 'GREEN': '#4e944f', 'YELLOW': '#ffb347', 'BLUE': '#5f4b8b',
        'ORANGE': '#ff9800', 'PURPLE': '#7c3f9a'
    },
    'space': {
        **COLORS,
        'BG_DARK': '#05051b', 'BG_LIGHT': '#0f1724', 'WHITE': '#e6f0ff',
        'RED': '#ff4d6d', 'GREEN': '#7ef3c5', 'YELLOW': '#ffd166', 'BLUE': '#8ab4ff',
        'ACCENT': '#c084fc'
    },
    'tropical': {
        **COLORS,
        'BG_DARK': '#013220', 'BG_LIGHT': '#1b5e20', 'WHITE': '#f9fff8',
        'RED': '#ff6b6b', 'GREEN': '#2ecc71', 'YELLOW': '#ffd54f', 'BLUE': '#00bcd4',
        'ACCENT': '#ff8a65'
    },
    'winter': {
        **COLORS,
        'BG_DARK': '#0b2d4a', 'BG_LIGHT': '#a9d6e5', 'WHITE': '#f0fbff',
        'RED': '#ff6b6b', 'GREEN': '#6fb3b8', 'YELLOW': '#f7f7f7', 'BLUE': '#7aa7ff',
        'ACCENT': '#b3cde0'
    }
}


# --- Función para ícono robot en preview (debe ir fuera del bucle) ---
def update_preview_icon(preview_lbl, is_ai_var):
    if is_ai_var and preview_lbl:
        if is_ai_var.get():
            preview_lbl.config(text='🤖')
        else:
            preview_lbl.config(text='')

# Función para selector de colores
def color_chooser(current_color):
    """Open color chooser dialog and return selected color"""
    try:
        from tkinter import colorchooser
        color = colorchooser.askcolor(color=current_color, title="Elegir color de ficha")
        return color[1] if color[1] else current_color
    except ImportError:
        # Fallback if colorchooser is not available
        return current_color

# Board paths for each color (coordinates on 15x15 grid)
PATHS = {
    'RED': [
        (6, 1), (6, 2), (6, 3), (6, 4), (6, 5),
        (5, 6), (4, 6), (3, 6), (2, 6), (1, 6), (0, 6),
        (0, 7), (0, 8), (1, 8), (2, 8), (3, 8), (4, 8), (5, 8),
        (6, 9), (6, 10), (6, 11), (6, 12), (6, 13), (6, 14),
        (7, 14), (8, 14), (8, 13), (8, 12), (8, 11), (8, 10), (8, 9),
        (9, 8), (10, 8), (11, 8), (12, 8), (13, 8), (14, 8),
        (14, 7), (14, 6), (13, 6), (12, 6), (11, 6), (10, 6), (9, 6),
        (8, 5), (8, 4), (8, 3), (8, 2), (8, 1), (8, 0), (7, 0),
        (7, 1), (7, 2), (7, 3), (7, 4), (7, 5), (7, 6), (7, 7)
    ],
    'GREEN': [
        (13, 6), (12, 6), (11, 6), (10, 6), (9, 6),
        (8, 5), (8, 4), (8, 3), (8, 2), (8, 1), (8, 0),
        (7, 0), (6, 0),
        (6, 1), (6, 2), (6, 3), (6, 4), (6, 5),
        (5, 6), (4, 6), (3, 6), (2, 6), (1, 6), (0, 6),
        (0, 7), (0, 8),
        (1, 8), (2, 8), (3, 8), (4, 8), (5, 8),
        (6, 9), (6, 10), (6, 11), (6, 12), (6, 13), (6, 14),
        (7, 14), (8, 14),
        (8, 13), (8, 12), (8, 11), (8, 10), (8, 9),
        (9, 8), (10, 8), (11, 8), (12, 8), (13, 8), (14, 8),
        (14, 7),
        (13, 7), (12, 7), (11, 7), (10, 7), (9, 7), (8, 7), (7, 7)
    ],
    'YELLOW': [
        (8, 13), (8, 12), (8, 11), (8, 10), (8, 9),
        (9, 8), (10, 8), (11, 8), (12, 8), (13, 8), (14, 8),
        (14, 7), (14, 6),
        (13, 6), (12, 6), (11, 6), (10, 6), (9, 6),
        (8, 5), (8, 4), (8, 3), (8, 2), (8, 1), (8, 0),
        (7, 0), (6, 0),
        (6, 1), (6, 2), (6, 3), (6, 4), (6, 5),
        (5, 6), (4, 6), (3, 6), (2, 6), (1, 6), (0, 6),
        (0, 7), (0, 8),
        (1, 8), (2, 8), (3, 8), (4, 8), (5, 8),
        (6, 9), (6, 10), (6, 11), (6, 12), (6, 13), (6, 14),
        (7, 14),
        (7, 13), (7, 12), (7, 11), (7, 10), (7, 9), (7, 8), (7, 7)
    ],
    'BLUE': [
        (1, 8), (2, 8), (3, 8), (4, 8), (5, 8),
        (6, 9), (6, 10), (6, 11), (6, 12), (6, 13), (6, 14),
        (7, 14), (8, 14),
        (8, 13), (8, 12), (8, 11), (8, 10), (8, 9),
        (9, 8), (10, 8), (11, 8), (12, 8), (13, 8), (14, 8),
        (14, 7), (14, 6),
        (13, 6), (12, 6), (11, 6), (10, 6), (9, 6),
        (8, 5), (8, 4), (8, 3), (8, 2), (8, 1), (8, 0),
        (7, 0), (6, 0),
        (6, 1), (6, 2), (6, 3), (6, 4), (6, 5),
        (5, 6), (4, 6), (3, 6), (2, 6), (1, 6), (0, 6),
        (0, 7),
        (1, 7), (2, 7), (3, 7), (4, 7), (5, 7), (6, 7), (7, 7)
    ]
}
# Home positions for pieces (where they start)
HOME_POSITIONS = {
    'RED': [(2, 2), (2, 4), (4, 2), (4, 4)],
    'GREEN': [(10, 2), (10, 4), (12, 2), (12, 4)],
    'YELLOW': [(10, 10), (10, 12), (12, 10), (12, 12)],
    'BLUE': [(2, 10), (2, 12), (4, 10), (4, 12)]
}

# Safe positions and checkpoints (now they are the same)
CHECKPOINT_POSITIONS = [(6, 2), (2, 6), (8, 12), (12, 8), (0, 6), (6, 14), (14, 8), (8, 0)]
# Puntos de descanso adicionales (puedes ajustar estos puntos según prefieras)
REST_POINTS = [
    (3, 6), (8, 9), (6, 4), (6, 12), (9, 6), (8, 2),(5,8),(12,8),   # puedes agregar más si lo deseas
]
# Casillas de salida (primer casilla al salir de casa para cada color)
START_POINTS = [
    PATHS['RED'][0],
    PATHS['GREEN'][0],
    PATHS['YELLOW'][0],
    PATHS['BLUE'][0]
]
# Home stretch positions (last 7 squares for each color, safe)
HOME_STRETCH_POSITIONS = set()
for color in PATHS:
    HOME_STRETCH_POSITIONS.update(PATHS[color][-7:])
SAFE_POSITIONS = CHECKPOINT_POSITIONS + START_POINTS + list(HOME_STRETCH_POSITIONS)

# Currency configuration
CURRENCY_CONFIG = {
    'WIN_REWARD': 100,  # Coins earned for winning a game
    'CHECKPOINT_REWARD': 10,  # Coins earned for reaching a checkpoint
    'CURRENCY_NAME': '🪙 Coins'  # Name and symbol for the currency
}


# Clase SoundManager: Maneja los efectos de sonido del juego.
# - Reproduce sonidos WAV desde la carpeta 'sounds' usando winsound.
# - Permite habilitar/deshabilitar sonidos globalmente o por usuario.

class SoundManager:
    """Manages game sound effects"""
    def __init__(self):
        # enabled: global availability (winsound on Windows)
        self.enabled = SOUND_ENABLED
        # user preference (can be toggled in config)
        self.user_enabled = True
        # simple initialization message
        if self.enabled:
            print("Sound system initialized (winsound).")

    def play(self, sound_name: str):
        """Play a named sound effect from the sounds folder (WAV).

        Busca el archivo WAV en sounds/<sound_name>/<sound_name>.wav y lo reproduce.
        Si el archivo no existe, no hace nada.
        """
        if not (self.enabled and self.user_enabled):
            return

        import os
        base = os.path.join(os.path.dirname(__file__), 'sounds', sound_name, f'{sound_name}.wav')
        if os.path.exists(base):
            try:
                winsound.PlaySound(base, winsound.SND_FILENAME | winsound.SND_ASYNC)
            except Exception as e:
                print(f"Error playing sound '{sound_name}': {e}")
        else:
            print(f"No sound file found for '{sound_name}' at {base}")

    def stop_all(self):
        """Stop any playing sound(s)."""
        try:
            # Stop any playing sound
            winsound.PlaySound(None, winsound.SND_PURGE)
        except Exception:
            try:
                winsound.PlaySound(None, 0)
            except Exception:
                pass


# Clase DiceWidget: Representa un dado gráfico dibujado en un Canvas.
# - Dibuja un dado con puntos según el valor (1-6).
# - Incluye animación de tirada con callback para el resultado.

class DiceWidget:
    """A small dice widget drawn on a Canvas."""

    def __init__(self, parent, size=100):
        self.parent = parent
        self.size = size
        self.canvas = tk.Canvas(parent, width=size, height=size, bg=COLORS['BG_LIGHT'], highlightthickness=0)
        self.value = 1
        self.is_rolling = False
        self.draw_dice()

    def draw_dice(self):
        self.canvas.delete('all')
        margin = 10
        self.canvas.create_rectangle(margin, margin, self.size - margin, self.size - margin,
                                     fill=COLORS['WHITE'], outline=COLORS['BLACK'], width=3)

        center = self.size / 2
        offset = 20
        dot_radius = 6

        dot_positions = {
            1: [(center, center)],
            2: [(center - offset, center - offset), (center + offset, center + offset)],
            3: [(center - offset, center - offset), (center, center), (center + offset, center + offset)],
            4: [(center - offset, center - offset), (center + offset, center - offset),
                (center - offset, center + offset), (center + offset, center + offset)],
            5: [(center - offset, center - offset), (center + offset, center - offset),
                (center, center), (center - offset, center + offset), (center + offset, center + offset)],
            6: [(center - offset, center - offset), (center + offset, center - offset),
                (center - offset, center), (center + offset, center),
                (center - offset, center + offset), (center + offset, center + offset)]
        }

        for pos in dot_positions.get(self.value, []):
            x, y = pos
            self.canvas.create_oval(x - dot_radius, y - dot_radius,
                                   x + dot_radius, y + dot_radius,
                                   fill='#222222', outline='#111111')

    def set_value(self, value):
        self.value = max(1, min(6, int(value)))
        self.draw_dice()

    def roll_animation(self, callback=None):
        if self.is_rolling:
            return
        self.is_rolling = True
        steps = 6

        def step(i):
            if i < steps:
                self.set_value(random.randint(1, 6))
                self.canvas.after(60, lambda: step(i + 1))
            else:
                final = random.randint(1, 6)
                self.set_value(final)
                self.is_rolling = False
                if callback:
                    callback(final)

        step(0)

    def pack(self, **kwargs):
        self.canvas.pack(**kwargs)

    def grid(self, **kwargs):
        self.canvas.grid(**kwargs)


# Clase Piece: Representa una ficha del juego.
# - Cada ficha pertenece a un jugador y tiene un ID (0-3).
# - Maneja su posición, estado (en casa, en movimiento, terminada) y elementos gráficos en el Canvas.

class Piece:
    """Represents a game piece"""
    
    def __init__(self, player, piece_id):
        self.player = player
        self.piece_id = piece_id
        self.position = -1  # -1 means at home
        self.is_at_home = True
        self.is_finished = False
        self.canvas_id = None
        self.text_id = None
    
    def get_coordinates(self):
        """Get the current board coordinates"""
        if self.is_at_home:
            return HOME_POSITIONS[self.player.color][self.piece_id]
        elif self.is_finished:
            return (7, 7)  # Center position
        else:
            return PATHS[self.player.color][self.position]
    
    def can_move(self, dice_value):
        """Check if piece can move"""
        if self.is_finished:
            return False
        if self.is_at_home and dice_value != 6:
            return False
        if not self.is_at_home:
            new_pos = self.position + dice_value
            if new_pos >= len(PATHS[self.player.color]):
                return False
        return True
    
    def move(self, dice_value):
        """Move the piece"""
        if not self.can_move(dice_value):
            return False
        
        if self.is_at_home:
            if dice_value == 6:
                self.is_at_home = False
                self.position = 0
                return True
        else:
            new_pos = self.position + dice_value
            if new_pos >= len(PATHS[self.player.color]):
                self.is_finished = True
                self.position = len(PATHS[self.player.color]) - 1
            else:
                self.position = new_pos
            return True
        
        return False


# Clase Player: Representa a un jugador en el juego.
# - Cada jugador tiene un color, nombre, avatares, y 4 fichas.
# - Incluye lógica para IA, monedas, y métodos para verificar movimientos.

class Player:
    """Represents a player in the game"""

    def __init__(self, color, is_ai=False, name=None, avatar_path=None):
        self.color = color
        self.is_ai = is_ai
        self.name = name or color
        self.avatar_path = avatar_path
        self.pieces = [Piece(self, i) for i in range(4)]
        self.finished_count = 0
        self.coins = 0  # Currency for the player
    
    def has_valid_move(self, dice_value):
        """Check if player has any valid move"""
        return any(piece.can_move(dice_value) for piece in self.pieces)
    
    def get_movable_pieces(self, dice_value):
        """Get list of pieces that can move"""
        return [piece for piece in self.pieces if piece.can_move(dice_value)]


# Clase LudoGame: Clase principal del juego de Ludo.
# - Maneja la interfaz de usuario, el estado del juego, jugadores, tablero, animaciones, IA, sonidos, y funcionalidades como guardar/cargar partidas.
# - Es la clase central que coordina todas las partes del juego.

class LudoGame:
    """Main LUDO game class"""

    def __init__(self, root, username=""):
        self.root = root
        self.root.title(f"LUDO Game - Usuario: {username}")
        self.root.configure(bg=COLORS['BG_DARK'])
        self.current_username = username
        
        # Initialize sound manager
        self.sound_manager = SoundManager()
        
        # Game state
        self.players = []
        self.current_player_idx = 0
        self.dice_value = 0
        self.game_started = False
        self.selected_piece = None
        self.players_config = []
        self._avatar_thumbs = {}
        # Inicializar config como dict vacío para evitar None
        self.config = {}
        # Inicializar theme_colors con valor seguro
        self.theme_colors = THEME_COLORS.get('classic', COLORS)
        # Setup UI primero
        self.setup_ui()

        # Cargar configuración después de inicializar la UI
        self.config = self.load_config() if hasattr(self, 'load_config') else {}
        self.theme_colors = THEME_COLORS.get(self.config.get('theme', 'classic'), COLORS)
        # Aplicar preferencia de animaciones rápidas
        global ANIMATION_DELAY
        if self.config.get('animation_fast', False):
            ANIMATION_DELAY = 6
        else:
            ANIMATION_DELAY = 12
        # Aplicar tema visual
        self.set_theme(self.config.get('theme', 'classic'))

        self.show_start_screen()




class LoginWindow:
    def __init__(self, root, on_success):
        self.root = root
        self.on_success = on_success

        self.window = tk.Toplevel(root)
        self.window.title("Login - Ludo Game")
        self.window.geometry("400x400")
        self.window.configure(bg=COLORS['BG_LIGHT'])
        self.window.transient(root)
        self.window.grab_set()

        # Título
        tk.Label(self.window, text="🎲 LUDO GAME", font=('Arial', 20, 'bold'),
                 bg=COLORS['BG_LIGHT'], fg=COLORS['WHITE']).pack(pady=10)

        tk.Label(self.window, text="Iniciar Sesión", font=('Arial', 16, 'bold'),
                 bg=COLORS['BG_LIGHT'], fg=COLORS['WHITE']).pack(pady=5)

        # Campos de entrada
        input_frame = tk.Frame(self.window, bg=COLORS['BG_LIGHT'])
        input_frame.pack(pady=10)

        tk.Label(input_frame, text="Usuario:", bg=COLORS['BG_LIGHT'], fg=COLORS['WHITE'],
                 font=('Arial', 12)).grid(row=0, column=0, sticky='w', pady=5)
        self.username_entry = tk.Entry(input_frame, width=30, font=('Arial', 12))
        self.username_entry.grid(row=0, column=1, pady=5, padx=10)

        tk.Label(input_frame, text="Contraseña:", bg=COLORS['BG_LIGHT'], fg=COLORS['WHITE'],
                 font=('Arial', 12)).grid(row=1, column=0, sticky='w', pady=5)
        self.password_entry = tk.Entry(input_frame, show="*", width=30, font=('Arial', 12))
        self.password_entry.grid(row=1, column=1, pady=5, padx=10)

        tk.Label(input_frame, text="IP Servidor:", bg=COLORS['BG_LIGHT'], fg=COLORS['WHITE'],
                 font=('Arial', 12)).grid(row=2, column=0, sticky='w', pady=5)
        self.server_ip_entry = tk.Entry(input_frame, width=30, font=('Arial', 12))
        self.server_ip_entry.grid(row=2, column=1, pady=5, padx=10)
        self.server_ip_entry.insert(0, "192.168.X.X")  # <-- CAMBIA ESTO POR TU IP

        # Botones
        button_frame = tk.Frame(self.window, bg=COLORS['BG_LIGHT'])
        button_frame.pack(pady=15)

        tk.Button(button_frame, text="🔓 Iniciar sesión", command=self.login,
                  bg=COLORS['GREEN'], fg=COLORS['WHITE'], font=('Arial', 12, 'bold'),
                  padx=20, pady=8, relief='raised', bd=3).pack(pady=5)

        tk.Button(button_frame, text="📝 Registrarse", command=self.register,
                  bg=COLORS['BLUE'], fg=COLORS['WHITE'], font=('Arial', 12, 'bold'),
                  padx=20, pady=8, relief='raised', bd=3).pack(pady=5)

        # Etiqueta para mensajes
        self.message_label = tk.Label(self.window, text="", font=('Arial', 10),
                                      bg=COLORS['BG_LIGHT'], fg=COLORS['YELLOW'])
        self.message_label.pack(pady=5)

        # Enfocar en el campo de usuario
        self.username_entry.focus()

    def show_message(self, message, is_error=False):
        """Mostrar mensaje de error o éxito"""
        color = COLORS['RED'] if is_error else COLORS['GREEN']
        self.message_label.config(text=message, fg=color)

    def login(self):
        username = self.username_entry.get().strip()
        password = self.password_entry.get().strip()
        server_ip = self.server_ip_entry.get().strip()

        if not username or not password:
            self.show_message("Por favor completa todos los campos", is_error=True)
            return

        try:
            # Mostrar indicador de carga
            self.show_message("Conectando al servidor...")
            self.username_entry.config(state='disabled')
            self.password_entry.config(state='disabled')

            # Hacer petición POST al backend
            response = requests.post(f"http://{server_ip}:8000/login",
                                   json={"username": username, "password": password},
                                   timeout=10)

            if response.status_code == 200:
                data = response.json()
                if data.get("success"):
                    self.show_message(f"¡Bienvenido {username}!", is_error=False)
                    self.window.after(1000, lambda: self._success_login(username))
                else:
                    self.show_message("Usuario o contraseña incorrectos", is_error=True)
            else:
                self.show_message(f"Error del servidor: {response.status_code}", is_error=True)

        except requests.exceptions.ConnectionError:
            self.show_message(f"Servidor no disponible en {server_ip}:8000. Verifica la IP y que el backend esté en ejecución.", is_error=True)
        except requests.exceptions.Timeout:
            self.show_message("Tiempo de conexión agotado", is_error=True)
        except Exception as e:
            self.show_message(f"Error inesperado: {str(e)}", is_error=True)
        finally:
            # Rehabilitar campos
            self.username_entry.config(state='normal')
            self.password_entry.config(state='normal')
            self.username_entry.focus()

    def register(self):
        username = self.username_entry.get().strip()
        password = self.password_entry.get().strip()
        server_ip = self.server_ip_entry.get().strip()

        if not username or not password:
            self.show_message("Por favor completa todos los campos", is_error=True)
            return

        if len(username) < 3:
            self.show_message("El nombre de usuario debe tener al menos 3 caracteres", is_error=True)
            return

        if len(password) < 6:
            self.show_message("La contraseña debe tener al menos 6 caracteres", is_error=True)
            return

        try:
            # Mostrar indicador de carga
            self.show_message("Registrando usuario...")
            self.username_entry.config(state='disabled')
            self.password_entry.config(state='disabled')

            # Hacer petición POST al backend
            response = requests.post(f"http://{server_ip}:8000/register",
                                   json={"username": username, "password": password},
                                   timeout=10)

            if response.status_code == 200:
                data = response.json()
                if data.get("success"):
                    self.show_message("¡Usuario registrado exitosamente!", is_error=False)
                    self.window.after(1500, lambda: self.show_message("Ahora puedes iniciar sesión", is_error=False))
                else:
                    self.show_message(data.get("message", "Error al registrar usuario"), is_error=True)
            elif response.status_code == 400:
                data = response.json()
                self.show_message(data.get("message", "Datos inválidos"), is_error=True)
            else:
                self.show_message(f"Error del servidor: {response.status_code}", is_error=True)

        except requests.exceptions.ConnectionError:
            self.show_message(f"Servidor no disponible en {server_ip}:8000. Verifica la IP y que el backend esté en ejecución.", is_error=True)
        except requests.exceptions.Timeout:
            self.show_message("Tiempo de conexión agotado", is_error=True)
        except Exception as e:
            self.show_message(f"Error inesperado: {str(e)}", is_error=True)
        finally:
            # Rehabilitar campos
            self.username_entry.config(state='normal')
            self.password_entry.config(state='normal')
            self.username_entry.focus()

    def _success_login(self, username):
        """Manejar login exitoso"""
        self.window.destroy()
        self.on_success(username)
        # Main container
        main_frame = tk.Frame(self.root, bg=COLORS['BG_DARK'])
        main_frame.pack(expand=True, fill='both', padx=20, pady=20)
        
        # Left panel - Game board
        board_frame = tk.Frame(main_frame, bg=COLORS['BG_DARK'])
        board_frame.pack(side='left', padx=10)
        
        # Canvas for board
        self.board_canvas = tk.Canvas(board_frame, width=BOARD_SIZE, height=BOARD_SIZE,
                                     bg=COLORS['WHITE'], highlightthickness=0)
        self.board_canvas.pack()
        self.board_canvas.bind('<Button-1>', self.on_board_click)
        
        # Right panel - Controls
        control_frame = tk.Frame(main_frame, bg=COLORS['BG_LIGHT'], padx=20, pady=20)
        control_frame.pack(side='right', fill='y')
        
        # Title
        title_label = tk.Label(control_frame, text="🎲 LUDO GAME",
                              font=('Arial', 24, 'bold'),
                              bg=COLORS['BG_LIGHT'], fg=COLORS['WHITE'])
        title_label.pack(pady=10)

        # Current user indicator
        self.user_label = tk.Label(control_frame, text=f"👤 Usuario: {self.current_username}",
                                  font=('Arial', 12, 'bold'),
                                  bg=COLORS['BG_LIGHT'], fg=COLORS['GREEN'])
        self.user_label.pack(pady=5)

        # Current player indicator
        self.player_label = tk.Label(control_frame, text="",
                                    font=('Arial', 16, 'bold'),
                                    bg=COLORS['BG_LIGHT'], fg=COLORS['WHITE'])
        self.player_label.pack(pady=10)

        # Coins label
        self.coins_label = tk.Label(control_frame, text="",
                                   font=('Arial', 14),
                                   bg=COLORS['BG_LIGHT'], fg=COLORS['WHITE'])
        self.coins_label.pack(pady=10)
        
        # Dice widget
        self.dice = DiceWidget(control_frame, size=120)
        self.dice.pack(pady=20)
        
        # Roll button
        self.roll_button = tk.Button(control_frame, text="🎲 ROLL DICE",
                                     font=('Arial', 14, 'bold'),
                                     command=self.roll_dice,
                                     bg=COLORS['WHITE'], fg=COLORS['BLACK'],
                                     padx=20, pady=10, state='disabled')
        self.roll_button.pack(pady=10)
        
        # Status label
        self.status_label = tk.Label(control_frame, text="",
                                    font=('Arial', 12),
                                    bg=COLORS['BG_LIGHT'], fg=COLORS['WHITE'],
                                    wraplength=250)
        self.status_label.pack(pady=20)
        
        # New game button
        new_game_btn = tk.Button(control_frame, text="New Game",
                                font=('Arial', 12),
                                command=self.show_start_screen,
                                bg=COLORS['WHITE'], fg=COLORS['BLACK'],
                                padx=15, pady=5)
        new_game_btn.pack(pady=10)

        # Save game button
        save_game_btn = tk.Button(control_frame, text="Save Game",
                                 font=('Arial', 12),
                                 command=self.save_game,
                                 bg=COLORS['WHITE'], fg=COLORS['BLACK'],
                                 padx=15, pady=5)
        save_game_btn.pack(pady=10)
        
        # Draw initial board
        self.draw_board()

    def load_config(self):
        """Load config from config.json if available"""
        cfg_path = os.path.join(os.path.dirname(__file__), 'config.json')
        try:
            if os.path.exists(cfg_path):
                with open(cfg_path, 'r', encoding='utf-8') as f:
                    self.config = json.load(f)
            else:
                self.config = {'sounds_enabled': True, 'theme': 'classic'}
        except Exception:
            self.config = {'sounds_enabled': True, 'theme': 'classic'}

        # Initialize piece colors if not present
        if 'piece_colors' not in self.config:
            self.config['piece_colors'] = {
                'RED': COLORS['RED'],
                'GREEN': COLORS['GREEN'],
                'YELLOW': COLORS['YELLOW'],
                'BLUE': COLORS['BLUE']
            }

        # Initialize piece shape if not present
        if 'piece_shape' not in self.config:
            self.config['piece_shape'] = 'round'

        # Apply to sound manager
        try:
            self.sound_manager.user_enabled = bool(self.config.get('sounds_enabled', True))
        except Exception:
            pass
        # Devolver siempre el diccionario de configuración para evitar None
        return self.config

    def save_config(self):
        """Save config to config.json"""
        cfg_path = os.path.join(os.path.dirname(__file__), 'config.json')
        try:
            with open(cfg_path, 'w', encoding='utf-8') as f:
                json.dump(self.config, f, indent=2, ensure_ascii=False)
        except Exception as e:
            print(f"Warning: could not save config: {e}")

    def modern_button(self, parent, text, command):
        return tk.Button(parent, text=text, command=command,
                         font=('Arial', 14, 'bold'),
                         bg=COLORS['WHITE'], fg=COLORS['BLACK'],
                         activebackground=COLORS['BG_LIGHT'],
                         activeforeground=COLORS['WHITE'],
                         relief='raised', bd=2, padx=20, pady=12, cursor='hand2')

    def show_start_screen(self):
        win = tk.Toplevel(self.root)
        win.title("Menú Principal")
        win.configure(bg=COLORS['BG_LIGHT'])
        win.geometry("800x600")
        win.transient(self.root)
        win.grab_set()

        # Fondo decorativo temático
        theme = self.config.get('theme', 'classic')
        theme_colors = THEME_COLORS.get(theme, COLORS)
        canvas = tk.Canvas(win, width=520, height=180, bg=theme_colors.get('BG_DARK', COLORS['BG_DARK']), highlightthickness=0)
        canvas.pack()
        if theme == 'halloween':
            # Luna
            canvas.create_oval(60, 30, 180, 150, fill='#f7e7a6', outline='#f7e7a6')
            # Calabaza
            canvas.create_oval(340, 80, 470, 170, fill=theme_colors.get('ORANGE', '#ff9800'), outline='#d35400', width=4)
            canvas.create_rectangle(400, 60, 420, 90, fill='#a0522d', outline='')
            # Ojos y boca
            canvas.create_polygon(370, 120, 380, 110, 390, 120, fill='#000', outline='')
            canvas.create_polygon(420, 120, 430, 110, 440, 120, fill='#000', outline='')
            canvas.create_arc(390, 130, 440, 160, start=0, extent=-180, fill='#000', outline='')
            # Título
            canvas.create_text(260, 60, text="LUDO HALLOWEEN", font=('Arial', 32, 'bold'), fill=theme_colors.get('ORANGE', '#ff9800'))
        else:
            canvas.create_oval(60, 30, 460, 170, fill=theme_colors.get('BLUE', COLORS['BLUE']), outline=theme_colors.get('WHITE', COLORS['WHITE']), width=6)
            canvas.create_text(260, 100, text="LUDO", font=('Arial', 38, 'bold'), fill=theme_colors.get('WHITE', COLORS['WHITE']))

        btns = tk.Frame(win, bg=COLORS['BG_LIGHT'])
        btns.pack(expand=True, pady=10)
        self.modern_button(btns, "Jugar", lambda: [win.destroy(), self.open_player_customization()]).pack(pady=10, fill='x', padx=60)
        self.modern_button(btns, "Cargar partida", lambda: self.open_load_game(win)).pack(pady=10, fill='x', padx=60)
        self.modern_button(btns, "Instrucciones", lambda: self.open_instructions(win)).pack(pady=10, fill='x', padx=60)
        self.modern_button(btns, "Ver Ranking", lambda: [win.destroy(), self.show_ranking()]).pack(pady=10, fill='x', padx=60)
        self.modern_button(btns, "Configuración", lambda: [win.destroy(), self.show_config_window()]).pack(pady=10, fill='x', padx=60)
        self.modern_button(btns, "Ver Avatares", lambda: self.show_avatar_preview(win)).pack(pady=10, fill='x', padx=60)
        self.modern_button(btns, "Ver Fichas", lambda: self.show_piece_preview(win)).pack(pady=10, fill='x', padx=60)
        self.modern_button(btns, "Ver Tableros", lambda: self.show_board_preview(win)).pack(pady=10, fill='x', padx=60)
        self.modern_button(btns, "Ver Estilos", lambda: self.show_style_preview(win)).pack(pady=10, fill='x', padx=60)
        self.modern_button(btns, "Salir", self.root.destroy).pack(pady=10, fill='x', padx=60)

    def show_config_window(self):
        win = tk.Toplevel(self.root)
        win.title("Configuración")
        win.configure(bg=COLORS['BG_LIGHT'])
        win.geometry("600x500")
        win.transient(self.root)
        win.grab_set()

        # Título principal
        title_frame = tk.Frame(win, bg=COLORS['BG_DARK'])
        title_frame.pack(fill='x', pady=10)
        tk.Label(title_frame, text="⚙️ CONFIGURACIÓN", font=('Arial', 24, 'bold'),
                 bg=COLORS['BG_DARK'], fg=COLORS['WHITE']).pack(pady=10)

        # Frame principal con scroll para más opciones
        main_frame = tk.Frame(win, bg=COLORS['BG_LIGHT'])
        main_frame.pack(fill='both', expand=True, padx=20, pady=10)

        # Canvas con scrollbar para contenido desplazable
        canvas = tk.Canvas(main_frame, bg=COLORS['BG_LIGHT'])
        scrollbar = ttk.Scrollbar(main_frame, orient='vertical', command=canvas.yview)
        scrollable_frame = tk.Frame(canvas, bg=COLORS['BG_LIGHT'])

        scrollable_frame.bind(
            "<Configure>",
            lambda e: canvas.configure(scrollregion=canvas.bbox("all"))
        )

        canvas.create_window((0, 0), window=scrollable_frame, anchor="nw")
        canvas.configure(yscrollcommand=scrollbar.set)

        # Configuración general
        config_frame = tk.LabelFrame(scrollable_frame, text="Configuración General",
                                   font=('Arial', 14, 'bold'), bg=COLORS['BG_LIGHT'], fg=COLORS['WHITE'])
        config_frame.pack(fill='x', pady=10, padx=10)

        # Modo desarrollador
        dev_var = tk.BooleanVar(value=self.config.get('dev_mode', False))
        def on_dev_toggle():
            self.config['dev_mode'] = dev_var.get()
            self.save_config()
        tk.Checkbutton(config_frame, text="Modo Desarrollador", variable=dev_var, command=on_dev_toggle,
                       bg=COLORS['BG_LIGHT'], fg=COLORS['WHITE'], selectcolor=COLORS['BG_DARK'],
                       font=('Arial', 12)).pack(pady=5, anchor='w')

        # Animaciones rápidas
        anim_var = tk.BooleanVar(value=self.config.get('animation_fast', False))
        def on_anim_toggle():
            self.config['animation_fast'] = anim_var.get()
            global ANIMATION_DELAY
            ANIMATION_DELAY = 6 if anim_var.get() else 12
            self.save_config()
        tk.Checkbutton(config_frame, text="Animaciones rápidas", variable=anim_var, command=on_anim_toggle,
                       bg=COLORS['BG_LIGHT'], fg=COLORS['WHITE'], selectcolor=COLORS['BG_DARK'],
                       font=('Arial', 12)).pack(pady=5, anchor='w')

        # Selector de temas con preview
        theme_frame = tk.LabelFrame(scrollable_frame, text="🎨 Temas Visuales",
                                   font=('Arial', 14, 'bold'), bg=COLORS['BG_LIGHT'], fg=COLORS['WHITE'])
        theme_frame.pack(fill='x', pady=10, padx=10)

        theme_var = tk.StringVar(value=self.config.get('theme', 'classic'))
        def on_theme_change(theme_name):
            self.config['theme'] = theme_name
            self.save_config()
            self.theme_colors = THEME_COLORS.get(theme_name, COLORS)
            # Actualizar preview
            update_theme_preview()
            # Aplicar cambios inmediatamente
            self.set_theme(theme_name)

        def update_theme_preview():
            theme_colors = THEME_COLORS.get(theme_var.get(), COLORS)
            preview_canvas.config(bg=theme_colors.get('BG_LIGHT', COLORS['BG_LIGHT']))
            preview_canvas.delete('all')
            # Dibujar preview del tablero
            cell_size = 15
            for x in range(10):
                for y in range(10):
                    if (x, y) in [(5,5)]:
                        preview_canvas.create_rectangle(x*cell_size, y*cell_size,
                                                       x*cell_size+cell_size, y*cell_size+cell_size,
                                                       fill='#FFD700', outline=theme_colors.get('BLACK', COLORS['BLACK']))
                    else:
                        preview_canvas.create_rectangle(x*cell_size, y*cell_size,
                                                       x*cell_size+cell_size, y*cell_size+cell_size,
                                                       fill=theme_colors.get('BG_LIGHT', COLORS['BG_LIGHT']),
                                                       outline=theme_colors.get('BLACK', COLORS['BLACK']))

        # Preview del tema
        preview_frame = tk.Frame(theme_frame, bg=COLORS['BG_LIGHT'])
        preview_frame.pack(fill='x', pady=5)
        tk.Label(preview_frame, text="Preview:", bg=COLORS['BG_LIGHT'], fg=COLORS['WHITE'],
                 font=('Arial', 10)).pack(side='left')
        preview_canvas = tk.Canvas(preview_frame, width=200, height=100, bg=COLORS['WHITE'])
        preview_canvas.pack(side='right', padx=10)

        # Botones de temas en grid
        themes_grid = tk.Frame(theme_frame, bg=COLORS['BG_LIGHT'])
        themes_grid.pack(fill='x', pady=5)

        themes_per_row = 4
        themes_list = list(THEME_COLORS.keys())
        for i, theme in enumerate(themes_list):
            btn_frame = tk.Frame(themes_grid, bg=COLORS['BG_LIGHT'])
            btn_frame.grid(row=i//themes_per_row, column=i%themes_per_row, padx=5, pady=5, sticky='ew')

            theme_colors = THEME_COLORS[theme]
            btn = tk.Button(btn_frame, text=theme.capitalize(),
                           command=lambda t=theme: on_theme_change(t),
                           bg=theme_colors.get('BG_LIGHT', COLORS['BG_LIGHT']),
                           fg=theme_colors.get('BLACK', COLORS['BLACK']),
                           font=('Arial', 10, 'bold'), relief='raised', bd=2)
            btn.pack(fill='x')

            # Indicador si está seleccionado
            if theme == theme_var.get():
                btn.config(relief='sunken', bd=4)

        # Configuración de colores de fichas
        pieces_frame = tk.LabelFrame(scrollable_frame, text="🎯 Colores de Fichas",
                                    font=('Arial', 14, 'bold'), bg=COLORS['BG_LIGHT'], fg=COLORS['WHITE'])
        pieces_frame.pack(fill='x', pady=10, padx=10)

        # Colores personalizados para cada jugador
        self.piece_colors = self.config.get('piece_colors', {
            'RED': COLORS['RED'],
            'GREEN': COLORS['GREEN'],
            'YELLOW': COLORS['YELLOW'],
            'BLUE': COLORS['BLUE']
        })

        colors_options = ['#DC3545', '#28A745', '#FFC107', '#007BFF', '#FF6B6B', '#4ECDC4',
                         '#45B7D1', '#96CEB4', '#FFEAA7', '#DDA0DD', '#98D8C8', '#F7DC6F',
                         '#BB8FCE', '#85C1E9', '#F8C471', '#82E0AA']

        for color_name in ['RED', 'GREEN', 'YELLOW', 'BLUE']:
            color_frame = tk.Frame(pieces_frame, bg=COLORS['BG_LIGHT'])
            color_frame.pack(fill='x', pady=5)

            tk.Label(color_frame, text=f"{color_name}:",
                    bg=COLORS['BG_LIGHT'], fg=COLORS[color_name],
                    font=('Arial', 12, 'bold')).pack(side='left', padx=5)

            color_var = tk.StringVar(value=self.piece_colors.get(color_name, COLORS[color_name]))

            def make_color_command(cn=color_name, cv=color_var):
                def set_color():
                    color = color_chooser(cv.get())
                    if color:
                        cv.set(color)
                        self.piece_colors[cn] = color
                        self.config['piece_colors'] = self.piece_colors
                        self.save_config()
                        update_pieces_preview()
                return set_color

            color_btn = tk.Button(color_frame, text="Elegir Color",
                                 command=make_color_command(),
                                 bg=color_var.get(), fg=COLORS['WHITE'],
                                 font=('Arial', 10))
            color_btn.pack(side='left', padx=5)

            # Preview de la ficha
            preview_piece = tk.Canvas(color_frame, width=30, height=30, bg=COLORS['BG_LIGHT'], highlightthickness=0)
            preview_piece.pack(side='left', padx=5)

            # Get current shape for preview
            current_shape = self.config.get('piece_shape', 'round')
            if current_shape == 'round':
                preview_piece.create_oval(5, 5, 25, 25, fill=color_var.get(), outline=COLORS['BLACK'], width=2)
            elif current_shape == 'square':
                preview_piece.create_rectangle(5, 5, 25, 25, fill=color_var.get(), outline=COLORS['BLACK'], width=2)
            elif current_shape == 'triangle':
                preview_piece.create_polygon(15, 5, 5, 25, 25, 25, fill=color_var.get(), outline=COLORS['BLACK'], width=2)

            preview_piece.create_text(15, 15, text="1", font=('Arial', 10, 'bold'), fill=COLORS['WHITE'])

        def update_pieces_preview():
            # Actualizar colores de las fichas en el tablero si existe
            if hasattr(self, 'players') and self.players:
                self.draw_board()

            # Actualizar previews en la ventana de configuración
            for color_name in ['RED', 'GREEN', 'YELLOW', 'BLUE']:
                color_var = tk.StringVar(value=self.piece_colors.get(color_name, COLORS[color_name]))
                # Update preview canvas for this color
                for widget in pieces_frame.winfo_children():
                    if isinstance(widget, tk.Frame):
                        for subwidget in widget.winfo_children():
                            if isinstance(subwidget, tk.Canvas) and subwidget != preview_canvas:
                                # Clear and redraw preview piece
                                subwidget.delete('all')
                                current_shape = self.config.get('piece_shape', 'round')
                                if current_shape == 'round':
                                    subwidget.create_oval(5, 5, 25, 25, fill=color_var.get(), outline=COLORS['BLACK'], width=2)
                                elif current_shape == 'square':
                                    subwidget.create_rectangle(5, 5, 25, 25, fill=color_var.get(), outline=COLORS['BLACK'], width=2)
                                elif current_shape == 'triangle':
                                    subwidget.create_polygon(15, 5, 5, 25, 25, 25, fill=color_var.get(), outline=COLORS['BLACK'], width=2)
                                subwidget.create_text(15, 15, text="1", font=('Arial', 10, 'bold'), fill=COLORS['WHITE'])

        # Configuración de forma de fichas
        shape_frame = tk.LabelFrame(scrollable_frame, text="🔵 Forma de Fichas",
                                   font=('Arial', 14, 'bold'), bg=COLORS['BG_LIGHT'], fg=COLORS['WHITE'])
        shape_frame.pack(fill='x', pady=10, padx=10)

        shape_var = tk.StringVar(value=self.config.get('piece_shape', 'round'))
        tk.Radiobutton(shape_frame, text="Redondas (actual)", variable=shape_var, value='round',
                      bg=COLORS['BG_LIGHT'], fg=COLORS['WHITE'], selectcolor=COLORS['BG_DARK'],
                      font=('Arial', 12)).pack(anchor='w', pady=2)
        tk.Radiobutton(shape_frame, text="Cuadradas", variable=shape_var, value='square',
                      bg=COLORS['BG_LIGHT'], fg=COLORS['WHITE'], selectcolor=COLORS['BG_DARK'],
                      font=('Arial', 12)).pack(anchor='w', pady=2)
        tk.Radiobutton(shape_frame, text="Triangulares", variable=shape_var, value='triangle',
                      bg=COLORS['BG_LIGHT'], fg=COLORS['WHITE'], selectcolor=COLORS['BG_DARK'],
                      font=('Arial', 12)).pack(anchor='w', pady=2)

        def on_shape_change():
            self.config['piece_shape'] = shape_var.get()
            self.save_config()
            if hasattr(self, 'players') and self.players:
                self.draw_board()

            # Actualizar previews en la ventana de configuración
            for color_name in ['RED', 'GREEN', 'YELLOW', 'BLUE']:
                for widget in pieces_frame.winfo_children():
                    if isinstance(widget, tk.Frame):
                        for subwidget in widget.winfo_children():
                            if isinstance(subwidget, tk.Canvas) and subwidget != preview_canvas:
                                # Clear and redraw preview piece
                                subwidget.delete('all')
                                current_shape = self.config.get('piece_shape', 'round')
                                color_var = tk.StringVar(value=self.piece_colors.get(color_name, COLORS[color_name]))
                                if current_shape == 'round':
                                    subwidget.create_oval(5, 5, 25, 25, fill=color_var.get(), outline=COLORS['BLACK'], width=2)
                                elif current_shape == 'square':
                                    subwidget.create_rectangle(5, 5, 25, 25, fill=color_var.get(), outline=COLORS['BLACK'], width=2)
                                elif current_shape == 'triangle':
                                    subwidget.create_polygon(15, 5, 5, 25, 25, 25, fill=color_var.get(), outline=COLORS['BLACK'], width=2)
                                subwidget.create_text(15, 15, text="1", font=('Arial', 10, 'bold'), fill=COLORS['WHITE'])

        tk.Button(shape_frame, text="Aplicar Forma", command=on_shape_change,
                 bg=COLORS['WHITE'], fg=COLORS['BLACK'], font=('Arial', 10)).pack(pady=5)

        # Botones de acción
        buttons_frame = tk.Frame(win, bg=COLORS['BG_LIGHT'])
        buttons_frame.pack(fill='x', pady=10)

        def apply_and_close():
            # Aplicar todos los cambios
            self.config['piece_colors'] = self.piece_colors
            self.config['piece_shape'] = shape_var.get()
            self.save_config()
            if hasattr(self, 'players') and self.players:
                self.draw_board()
            win.destroy()

        self.modern_button(buttons_frame, "✅ Aplicar y Cerrar", apply_and_close).pack(side='left', padx=10)
        self.modern_button(buttons_frame, "❌ Cancelar", win.destroy).pack(side='right', padx=10)

        # Configurar scrollbar
        canvas.pack(side='left', fill='both', expand=True)
        scrollbar.pack(side='right', fill='y')

        # Inicializar preview
        update_theme_preview()

    def open_instructions(self, parent=None):
        msg = (
            "Objetivo: Llevar todas tus fichas al centro.\n\n"
            "Turno: Tira el dado. Con 6, sacas ficha o repites turno.\n"
            "Capturas: En casillas no seguras, una ficha puede capturar a otra.\n"
            "Gana: Quien lleve sus 4 fichas al centro."
        )
        messagebox.showinfo("Instrucciones", msg, parent=parent or self.root)

    def open_load_game(self, parent=None):
        self.load_game()

    def open_player_customization(self):
        dlg = tk.Toplevel(self.root)
        dlg.title("Configuración de Jugadores")
        dlg.configure(bg=COLORS['BG_LIGHT'])
        dlg.geometry("720x520")
        dlg.transient(self.root)
        dlg.grab_set()

        tk.Label(dlg, text="Configurar Jugadores", font=('Arial', 20, 'bold'),
                 bg=COLORS['BG_LIGHT'], fg=COLORS['WHITE']).pack(pady=10)

        container = tk.Frame(dlg, bg=COLORS['BG_LIGHT'])
        container.pack(fill='both', expand=True, padx=16, pady=10)

        color_options = ['RED', 'GREEN', 'YELLOW', 'BLUE']
        self._cust_rows = []

        for i in range(4):
            row = tk.Frame(container, bg=COLORS['BG_LIGHT'])
            row.pack(fill='x', pady=8)

            enabled = tk.BooleanVar(value=(i < 2))
            tk.Checkbutton(row, text=f"Jugador {i+1}", variable=enabled,
                           bg=COLORS['BG_LIGHT'], fg=COLORS['WHITE'],
                           selectcolor=COLORS['BG_DARK']).pack(side='left', padx=6)

            name_var = tk.StringVar(value=f"Jugador {i+1}")
            name_entry = tk.Entry(row, textvariable=name_var, width=16)
            name_entry.pack(side='left', padx=6)

            color_var = tk.StringVar(value=color_options[i])
            color_menu = ttk.Combobox(row, values=color_options, textvariable=color_var, width=10, state='readonly')
            color_menu.pack(side='left', padx=6)

            # Checkbox para IA
            is_ai_var = tk.BooleanVar(value=False)
            tk.Checkbutton(row, text="IA", variable=is_ai_var,
                           bg=COLORS['BG_LIGHT'], fg=COLORS['YELLOW'],
                           selectcolor=COLORS['BG_DARK']).pack(side='left', padx=6)

            avatar_var = tk.StringVar(value="")
            preview_lbl = tk.Label(row, bg=COLORS['BG_LIGHT'])
            preview_lbl.pack(side='right', padx=6)

            def make_select_fn(var=avatar_var, lbl=preview_lbl):
                return lambda: self._select_avatar(var, lbl)

            tk.Button(row, text="Elegir avatar", command=make_select_fn(),
                      bg=COLORS['WHITE'], fg=COLORS['BLACK']).pack(side='right', padx=6)

            self._cust_rows.append({
                'enabled': enabled,
                'name': name_var,
                'color': color_var,
                'is_ai': is_ai_var,
                'avatar': avatar_var,
                'preview': preview_lbl
            })

        action_row = tk.Frame(dlg, bg=COLORS['BG_LIGHT'])
        action_row.pack(pady=12)
        self.modern_button(action_row, "Aceptar", lambda: self._save_players_and_start(dlg)).pack(side='left', padx=8)
        self.modern_button(action_row, "Cancelar", dlg.destroy).pack(side='left', padx=8)

    def _select_avatar(self, path_var, preview_label):
        filetypes = [("PNG", "*.png"), ("Images", "*.png;*.jpg;*.jpeg;*.webp")]
        p = filedialog.askopenfilename(title="Elegir avatar", filetypes=filetypes)
        if not p:
            return
        path_var.set(p)
        try:
            img = Image.open(p).convert('RGBA')
            img.thumbnail((40, 40))
            tkimg = ImageTk.PhotoImage(img)
            preview_label.configure(image=tkimg)
            preview_label.image = tkimg
        except Exception:
            messagebox.showerror("Avatar", "No se pudo cargar la imagen.")

    def _save_players_and_start(self, dialog):
        rows = [r for r in self._cust_rows if r['enabled'].get()]
        if len(rows) < 2:
            messagebox.showerror("Jugadores", "Seleccione al menos 2 jugadores.", parent=dialog)
            return
        chosen_colors = [r['color'].get() for r in rows]
        chosen_names = [r['name'].get().strip() for r in rows]
        if len(set(chosen_colors)) != len(chosen_colors):
            messagebox.showerror("Colores", "Cada jugador debe tener un color único.", parent=dialog)
            return
        if len(set(chosen_names)) != len(chosen_names):
            messagebox.showerror("Nombres", "Cada jugador debe tener un nombre único.", parent=dialog)
            return
        self.players_config = []
        for r in rows:
            self.players_config.append({
                'name': r['name'].get().strip() or "Jugador",
                'color': r['color'].get(),
                'is_ai': r['is_ai'].get(),
                'avatar': r['avatar'].get() or None
            })
        dialog.destroy()
        self.start_game_from_config()

    def start_game_from_config(self):
        if not self.players_config:
            self.setup_players_dialog()
            return
        self.players = [Player(cfg['color'], is_ai=cfg['is_ai'], name=cfg['name'], avatar_path=cfg['avatar']) for cfg in self.players_config]
        self.current_player_idx = 0
        self.game_started = True
        self.dice_value = 0
        self.roll_button.config(state='normal')
        self.update_current_player_display()
        self.draw_board()
        self.update_status("Game started! Roll the dice.")
        # Play start game sound
        try:
            self.sound_manager.play('start_game')
        except Exception:
            pass
        
        # Si el primer jugador es IA, iniciar su turno
        if self.players[0].is_ai:
            # Start AI turn after short delay
            self.root.after(1000, self.ai_play_turn)
    
    def setup_players_dialog(self):
        """Show dialog to setup players"""
        dialog = tk.Toplevel(self.root)
        dialog.title("Setup Players")
        dialog.configure(bg=COLORS['BG_LIGHT'])
        dialog.transient(self.root)
        dialog.grab_set()
        
        # Center dialog
        dialog.geometry("400x500")
        
        tk.Label(dialog, text="Select Players", font=('Arial', 18, 'bold'),
                bg=COLORS['BG_LIGHT'], fg=COLORS['WHITE']).pack(pady=20)
        
        # Player selection
        self.player_vars = {}
        colors = ['RED', 'GREEN', 'YELLOW', 'BLUE']
        
        for color in colors:
            frame = tk.Frame(dialog, bg=COLORS['BG_LIGHT'])
            frame.pack(pady=10, padx=20, fill='x')
            
            var = tk.BooleanVar(value=True)
            self.player_vars[color] = var
            
            cb = tk.Checkbutton(frame, text=f"{color} Player",
                              variable=var, font=('Arial', 14),
                              bg=COLORS['BG_LIGHT'], fg=COLORS[color],
                              selectcolor=COLORS['BG_DARK'])
            cb.pack(side='left')
        
        # Start button
        start_btn = tk.Button(dialog, text="Start Game", font=('Arial', 14, 'bold'),
                            command=lambda: self.start_game(dialog),
                            bg=COLORS['WHITE'], fg=COLORS['BLACK'],
                            padx=30, pady=10)
        start_btn.pack(pady=30)
    
    def start_game(self, dialog):
        """Start the game with selected players"""
        selected_colors = [color for color, var in self.player_vars.items() if var.get()]
        
        if len(selected_colors) < 2:
            messagebox.showerror("Error", "Please select at least 2 players!")
            return
        
        dialog.destroy()
        
        # Initialize players
        self.players = [Player(color) for color in selected_colors]
        self.current_player_idx = 0
        self.game_started = True
        self.dice_value = 0
        
        # Enable roll button
        self.roll_button.config(state='normal')
        
        # Update display
        self.update_current_player_display()
        self.draw_board()
        self.update_status("Game started! Roll the dice.")
    
    def draw_board(self):
        self.board_canvas.delete("all")
        # After deleting all canvas items, clear stored canvas ids on pieces
        # so draw_piece will create new canvas objects instead of trying to move missing ones.
        if hasattr(self, 'players') and self.players:
            for player in self.players:
                for piece in player.pieces:
                    piece.canvas_id = None
                    piece.text_id = None
        # Fade-in animación
        self.board_canvas.attributes = getattr(self.board_canvas, 'attributes', {})
        self.board_canvas.attributes['fade'] = 0
        def fade_step():
            alpha = self.board_canvas.attributes['fade']
            if alpha < 1.0:
                self.board_canvas.attributes['fade'] += 0.1
                self.board_canvas.after(20, fade_step)
        fade_step()
        # Fondo temático
        theme_img = getattr(self, 'theme_image', None)
        if theme_img:
            self.board_canvas.create_image(0, 0, anchor='nw', image=theme_img)
        else:
            self.board_canvas.create_rectangle(0, 0, BOARD_SIZE, BOARD_SIZE, fill=self.theme_colors['BG_LIGHT'], outline='')
        cell_size = BOARD_SIZE / GRID_SIZE
        for color, positions in HOME_POSITIONS.items():
            for pos in positions:
                x, y = pos
                x1 = x * cell_size
                y1 = y * cell_size
                self.board_canvas.create_rectangle(x1, y1, x1 + cell_size, y1 + cell_size,
                                                  fill=self.theme_colors[color], outline=self.theme_colors['BLACK'])

        for color, path in PATHS.items():
            for i, pos in enumerate(path):
                x, y = pos
                x1 = x * cell_size + 2
                y1 = y * cell_size + 2
                x2 = x1 + cell_size - 4
                y2 = y1 + cell_size - 4
                if i >= len(path) - 7:
                    fill_color = self.theme_colors[color]
                else:
                    fill_color = self.theme_colors['WHITE']
                self.board_canvas.create_rectangle(x1, y1, x2, y2,
                                                  fill=fill_color, outline=self.theme_colors['BLACK'])

        # --- Dibuja estrellas moradas en puntos de descanso y salida ---
        def draw_star(cx, cy, r, color):
            # Dibuja una estrella de 5 puntas centrada en (cx, cy) de radio r
            import math
            points = []
            for i in range(10):
                angle = math.pi / 2 + i * math.pi / 5
                radius = r if i % 2 == 0 else r * 0.4
                px = cx + radius * math.cos(angle)
                py = cy - radius * math.sin(angle)
                points.append((px, py))
            self.board_canvas.create_polygon(points, fill=color, outline=COLORS['BLACK'], width=2)

        star_radius = cell_size * 0.32
        star_color_rest = THEME_COLORS['halloween'].get('PURPLE', '#7c3f9a')
        star_color_start = COLORS['WHITE']
        # Estrella morada en puntos de descanso
        for pos in REST_POINTS:
            x, y = pos
            cx = x * cell_size + cell_size / 2
            cy = y * cell_size + cell_size / 2
            draw_star(cx, cy, star_radius, star_color_rest)
        # Estrella blanca en puntos de partida
        for pos in START_POINTS:
            x, y = pos
            cx = x * cell_size + cell_size / 2
            cy = y * cell_size + cell_size / 2
            draw_star(cx, cy, star_radius, star_color_start)
        center_x = 7 * cell_size
        center_y = 7 * cell_size
        self.board_canvas.create_rectangle(center_x, center_y,
                                          center_x + cell_size, center_y + cell_size,
                                          fill='#FFD700', outline=self.theme_colors['BLACK'], width=3)
        if self.game_started:
            for player in self.players:
                for piece in player.pieces:
                    self.draw_piece(piece)
        # --- NUEVO BLOQUE: Mostrar avatares de los jugadores ---
        if self.players:
            positions = {
                'RED': (BOARD_SIZE * 0.1, BOARD_SIZE * 0.1),
                'GREEN': (BOARD_SIZE * 0.9, BOARD_SIZE * 0.1),
                'YELLOW': (BOARD_SIZE * 0.9, BOARD_SIZE * 0.9),
                'BLUE': (BOARD_SIZE * 0.1, BOARD_SIZE * 0.9),
                'PURPLE': (BOARD_SIZE * 0.5, BOARD_SIZE * 0.1),
                'CYAN': (BOARD_SIZE * 0.5, BOARD_SIZE * 0.9)
            }

            for player in self.players:
                if not getattr(player, 'avatar_path', None):
                    continue
                try:
                    img = Image.open(player.avatar_path).convert('RGBA')
                    img.thumbnail((60, 60))
                    tkimg = ImageTk.PhotoImage(img)
                    player._avatar_img = tkimg  # mantener referencia
                    x, y = positions.get(player.color, (BOARD_SIZE/2, BOARD_SIZE/2))
                    self.board_canvas.create_image(x, y, image=tkimg, anchor='center')
                    self.board_canvas.create_text(x, y + 35, text=player.name,
                                                  fill=self.theme_colors['WHITE'],
                                                  font=('Arial', 10, 'bold'))
                except Exception as e:
                    print(f"Error cargando avatar para {player.name}: {e}")
    
    def draw_piece(self, piece):
        """Draw a game piece"""
        coords = piece.get_coordinates()
        x, y = coords
        cell_size = BOARD_SIZE / GRID_SIZE

        center_x = x * cell_size + cell_size / 2
        center_y = y * cell_size + cell_size / 2
        radius = cell_size / 3

        # Get piece color from custom colors or default
        piece_color = self.piece_colors.get(piece.player.color, COLORS[piece.player.color])
        piece_shape = self.config.get('piece_shape', 'round')

        # Draw piece
        # If canvas objects exist, move them to new coords; otherwise create them
        if piece.canvas_id and piece.text_id:
            # Move existing objects to center
            bbox = self.board_canvas.bbox(piece.canvas_id)
            if bbox:
                cur_x = (bbox[0] + bbox[2]) / 2
                cur_y = (bbox[1] + bbox[3]) / 2
                dx = center_x - cur_x
                dy = center_y - cur_y
                self.board_canvas.move(piece.canvas_id, dx, dy)
                self.board_canvas.move(piece.text_id, dx, dy)
        else:
            # Create piece based on shape
            if piece_shape == 'round':
                # Circular piece (default)
                piece.canvas_id = self.board_canvas.create_oval(
                    center_x - radius, center_y - radius,
                    center_x + radius, center_y + radius,
                    fill=piece_color, outline=COLORS['BLACK'], width=2
                )
            elif piece_shape == 'square':
                # Square piece
                piece.canvas_id = self.board_canvas.create_rectangle(
                    center_x - radius, center_y - radius,
                    center_x + radius, center_y + radius,
                    fill=piece_color, outline=COLORS['BLACK'], width=2
                )
            elif piece_shape == 'triangle':
                # Triangular piece
                piece.canvas_id = self.board_canvas.create_polygon(
                    center_x, center_y - radius,  # Top point
                    center_x - radius, center_y + radius,  # Bottom left
                    center_x + radius, center_y + radius,  # Bottom right
                    fill=piece_color, outline=COLORS['BLACK'], width=2
                )
            else:
                # Default to round if unknown shape
                piece.canvas_id = self.board_canvas.create_oval(
                    center_x - radius, center_y - radius,
                    center_x + radius, center_y + radius,
                    fill=piece_color, outline=COLORS['BLACK'], width=2
                )

            # Create text label
            piece.text_id = self.board_canvas.create_text(center_x, center_y,
                                                         text=str(piece.piece_id + 1),
                                                         font=('Arial', 12, 'bold'),
                                                         fill=COLORS['WHITE'])

    def animate_piece_move(self, piece, path_steps, on_complete=None, speed_delay=None):
        """Animate piece moving along path_steps (list of grid coords).
        Moves the canvas oval and text smoothly cell-by-cell.
        """
        cell_size = BOARD_SIZE / GRID_SIZE

        # Ensure canvas objects exist for the piece
        if not getattr(piece, 'canvas_id', None) or not getattr(piece, 'text_id', None):
            # create them so animation has something to move
            try:
                self.draw_piece(piece)
            except Exception:
                pass

        # Use provided speed_delay if given, otherwise global ANIMATION_DELAY
        delay = speed_delay if (speed_delay is not None) else ANIMATION_DELAY

        # Helper to move to next step index
        def move_to_step(index):
            if index >= len(path_steps):
                if on_complete:
                    on_complete()
                return

            # Play move sound for each step
            self.sound_manager.play('move_piece')

            target = path_steps[index]
            tx = target[0] * cell_size + cell_size / 2
            ty = target[1] * cell_size + cell_size / 2

            # Determine current position of the piece's oval
            bbox = self.board_canvas.bbox(piece.canvas_id) if piece.canvas_id else None
            if not bbox:
                # If no bbox, just call next
                self.root.after(delay, lambda: move_to_step(index + 1))
                return

            cur_x = (bbox[0] + bbox[2]) / 2
            cur_y = (bbox[1] + bbox[3]) / 2

            dx = tx - cur_x
            dy = ty - cur_y

            # Number of small incremental moves for smoothness
            steps = max(1, int(20))
            inc_x = dx / steps
            inc_y = dy / steps

            def step_move(i):
                if i < steps:
                    self.board_canvas.move(piece.canvas_id, inc_x, inc_y)
                    if piece.text_id:
                        self.board_canvas.move(piece.text_id, inc_x, inc_y)
                    self.root.after(delay, lambda: step_move(i + 1))
                else:
                    # Ensure exact placement
                    bbox2 = self.board_canvas.bbox(piece.canvas_id)
                    if bbox2:
                        cx = (bbox2[0] + bbox2[2]) / 2
                        cy = (bbox2[1] + bbox2[3]) / 2
                        fix_dx = tx - cx
                        fix_dy = ty - cy
                        if abs(fix_dx) > 0.001 or abs(fix_dy) > 0.001:
                            self.board_canvas.move(piece.canvas_id, fix_dx, fix_dy)
                            if piece.text_id:
                                self.board_canvas.move(piece.text_id, fix_dx, fix_dy)
                    # proceed to next step
                    self.root.after(delay, lambda: move_to_step(index + 1))

            # Start small moves
            step_move(0)

        # Start animation sequence at first step
        move_to_step(0)
    
    def update_current_player_display(self):
        """Update the current player display"""
        if self.game_started and self.players:
            current_player = self.players[self.current_player_idx]
            display_name = getattr(current_player, 'name', current_player.color)
            self.player_label.config(text=f"Current: {display_name}",
                                   fg=COLORS[current_player.color])
            self.coins_label.config(text=f"Coins: {current_player.coins}")
    
    def update_status(self, message):
        """Update status message"""
        self.status_label.config(text=message)
    
    def roll_dice(self):
        """Roll the dice"""
        if not self.game_started:
            return
        
        self.roll_button.config(state='disabled')
        
        # Play dice roll sound
        self.sound_manager.play('dice_roll')
        
        def on_roll_complete(value):
            self.dice_value = value
            self.handle_dice_roll(value)
        
        self.dice.roll_animation(on_roll_complete)
    
    def ai_play_turn(self):
        """Ejecuta el turno de un jugador IA"""
        current_player = self.players[self.current_player_idx]
        
        if not current_player.is_ai:
            return
        
        # Deshabilitar botón de tirar dado
        self.roll_button.config(state='disabled')
        # Prevent clicks while AI is thinking
        self._ai_acting = True
        
        # Simular tirada de dado
        self.sound_manager.play('dice_roll')
        
        def on_ai_roll_complete(value):
            self.dice_value = value
            self.handle_ai_dice_roll(value)
        
        self.dice.roll_animation(on_ai_roll_complete)
    
    def handle_ai_dice_roll(self, value):
        """Maneja el resultado del dado para IA"""
        current_player = self.players[self.current_player_idx]
        
        if not current_player.has_valid_move(value):
            self.update_status(f"IA {current_player.name}: Sin movimientos válidos.")
            self.root.after(1500, self.next_turn)
        else:
            # Esperar un momento antes de mover
            self.root.after(800, lambda: self.ai_select_and_move(value))
    
    def ai_select_and_move(self, dice_value):
        """IA selecciona y mueve la mejor ficha"""
        current_player = self.players[self.current_player_idx]
        movable = current_player.get_movable_pieces(dice_value)

        if not movable:
            self.update_status(f"IA {current_player.name}: Sin movimientos válidos.")
            self.root.after(1500, self.next_turn)
            return

        # Estrategia de IA: priorizar
        # 1. Capturar fichas enemigas (máxima prioridad)
        # 2. Sacar fichas de casa (si es posible con 6)
        # 3. Mover la ficha más adelantada

        best_piece = None
        best_priority = -1

        for piece in movable:
            priority = 0

            # Prioridad 2 (baja/mediana): Sacar de casa
            if piece.is_at_home and dice_value == 6:
                priority = 50

            # Prioridad 1 (alta): Capturar
            if not piece.is_at_home:
                # Simular movimiento para ver si captura
                new_pos = piece.position + dice_value
                if new_pos < len(PATHS[current_player.color]):
                    future_coords = PATHS[current_player.color][new_pos]
                else:
                    future_coords = (7, 7)

                # Verificar si hay fichas enemigas en esa posición
                captured = False
                for player in self.players:
                    if player == current_player:
                        continue
                    for other_piece in player.pieces:
                        if (not other_piece.is_at_home and
                            not other_piece.is_finished and
                            other_piece.get_coordinates() == future_coords and
                            future_coords not in SAFE_POSITIONS):
                            priority = 100  # MÁXIMA prioridad para capturar
                            captured = True
                            break
                    if captured:
                        break

                # Prioridad 3: Mover la ficha más adelantada (solo si no captura)
                if priority < 100:
                    # Use position+1 so pieces further along score higher
                    priority = max(priority, piece.position + 1)

            if priority > best_priority:
                best_priority = priority
                best_piece = piece

        # Mover la mejor ficha
        if best_piece:
            self.update_status(f"IA {current_player.name} mueve ficha {best_piece.piece_id + 1}")
            # Move piece and preserve AI flow (move_piece will handle next turn)
            self.move_piece(best_piece, dice_value)
        else:
            # No piece selected for some reason; end turn
            self._ai_acting = False
            self.root.after(500, self.next_turn)
    
    def handle_dice_roll(self, value):
        """Handle the dice roll result"""
        current_player = self.players[self.current_player_idx]
        
        if not current_player.has_valid_move(value):
            self.update_status(f"No valid moves! Next player's turn.")
            self.root.after(1500, self.next_turn)
        else:
            movable = current_player.get_movable_pieces(value)
            if len(movable) == 1:
                # Auto-move if only one piece can move
                self.move_piece(movable[0], value)
            else:
                self.update_status(f"Rolled {value}! Click a piece to move.")
                # If current player is AI, choose automatically
                if current_player.is_ai:
                    self.root.after(700, lambda: self.ai_select_and_move(value))
    
    def on_board_click(self, event):
        """Handle board click"""
        # Ignore clicks during AI actions
        if getattr(self, '_ai_acting', False):
            return

        if not self.game_started or self.dice_value == 0:
            return
        
        # Find clicked piece
        clicked_items = self.board_canvas.find_overlapping(event.x - 10, event.y - 10,
                                                           event.x + 10, event.y + 10)
        
        current_player = self.players[self.current_player_idx]
        
        for item in clicked_items:
            for piece in current_player.pieces:
                if piece.canvas_id == item:
                    if piece.can_move(self.dice_value):
                        self.move_piece(piece, self.dice_value)
                        return
                    else:
                        # Invalid move attempt
                        self.update_status("Movimiento inválido.")
                        try:
                            self.sound_manager.play('invalid_move')
                        except Exception:
                            pass
                        return
    
    def move_piece(self, piece, dice_value):
        """Move a piece"""
        # Prepare movement and animate
        if not piece.move(dice_value):
            return

        # Build path steps: list of board coordinates (grid positions)
        path_steps = []
        # Starting logical position
        if piece.is_at_home:
            # If just moved out of home (position == 0)
            start_pos = -1
        else:
            start_pos = piece.position - dice_value

        # If starting at home, first step is PATHS[...] [0]
        if start_pos == -1:
            path_positions = list(range(0, piece.position + 1))
        else:
            path_positions = list(range(start_pos + 1, piece.position + 1))

        for pos_idx in path_positions:
            # guard for finishing index
            if pos_idx < 0:
                continue
            if pos_idx >= len(PATHS[piece.player.color]):
                # finished - center
                path_steps.append((7, 7))
            else:
                path_steps.append(PATHS[piece.player.color][pos_idx])

        # Block interactions during animation
        self._ai_acting = True
        self.roll_button.config(state='disabled')

        def after_animation():
            # After animation completes, check captures and win and handle next turn
            self.check_captures(piece)

            # Check if the piece landed on a checkpoint and play sound
            final_coords = piece.get_coordinates()
            if final_coords in CHECKPOINT_POSITIONS:
                self.sound_manager.play('checkpoint')

            # Check for win
            if all(p.is_finished for p in piece.player.pieces):
                self.update_status(f"🏆 {piece.player.color} WINS!")
                self.roll_button.config(state='disabled')
                self.sound_manager.play('win')
                # Add coins to winner
                piece.player.coins += CURRENCY_CONFIG['WIN_REWARD']
                # Add to ranking
                self.add_to_ranking(piece.player.color)
                # Show updated ranking
                self.root.after(500, lambda: self.show_ranking())
                messagebox.showinfo("Game Over", f"{piece.player.color} wins! +{CURRENCY_CONFIG['WIN_REWARD']} coins!")
                return

            # Next turn (extra turn on 6)
            if dice_value == 6:
                self.update_status(f"Rolled 6! Roll again.")
                self.dice_value = 0
                if piece.player.is_ai:
                    # small thinking delay then AI rolls again
                    self.root.after(900, lambda: self.ai_play_turn())
                else:
                    self._ai_acting = False
                    self.roll_button.config(state='normal')
            else:
                self._ai_acting = False
                self.next_turn()

        # Start animation
        if path_steps:
            self.animate_piece_move(piece, path_steps, on_complete=after_animation)
        else:
            # No intermediate steps (shouldn't happen) - finalize immediately
            after_animation()
    
    def check_captures(self, piece):
        """Check if piece captured another piece"""
        if piece.is_at_home or piece.is_finished:
            return
        
        coords = piece.get_coordinates()
        
        # Check if on safe position (descanso, checkpoint o salida)
        if coords in SAFE_POSITIONS:
            return
        
        # Check for other pieces at same position
        for player in self.players:
            if player == piece.player:
                continue

            for other_piece in player.pieces:
                if (not other_piece.is_at_home and not other_piece.is_finished and
                    other_piece.get_coordinates() == coords):
                    # Capture!
                    try:
                        capture_coords = other_piece.get_coordinates()
                    except Exception:
                        capture_coords = coords

                    reverse_steps = []
                    try:
                        if not other_piece.is_at_home and not other_piece.is_finished:
                            path = PATHS[other_piece.player.color]
                            idx = None
                            for i, pcoords in enumerate(path):
                                if pcoords == capture_coords:
                                    idx = i
                                    break
                            if idx is None:
                                reverse_steps = [capture_coords]
                            else:
                                for j in range(idx, -1, -1):
                                    reverse_steps.append(path[j])
                    except Exception:
                        reverse_steps = [capture_coords]

                    # Play capture sound immediately
                    self.sound_manager.play('capture')

                    # --- Efecto visual: parpadeo/fade durante la animación ---
                    def fade_effect(piece_obj, times=4, delay=60, on_end=None):
                        # Alterna la visibilidad de la ficha
                        def toggle(i):
                            if i >= times:
                                if on_end:
                                    on_end()
                                return
                            # Alternar color entre normal y fondo
                            if piece_obj.canvas_id:
                                cur_color = self.board_canvas.itemcget(piece_obj.canvas_id, 'fill')
                                if cur_color == COLORS[piece_obj.player.color]:
                                    self.board_canvas.itemconfig(piece_obj.canvas_id, fill=COLORS['WHITE'])
                                else:
                                    self.board_canvas.itemconfig(piece_obj.canvas_id, fill=COLORS[piece_obj.player.color])
                            self.root.after(delay, lambda: toggle(i + 1))
                        toggle(0)

                    def finish_capture_animation(op=other_piece, ply=player):
                        op.is_at_home = True
                        op.position = -1
                        op.canvas_id = None
                        op.text_id = None
                        self.update_status(f"{piece.player.color} captured {ply.color}!")
                        self.draw_board()
                        if not hasattr(piece.player, 'captures'):
                            piece.player.captures = 0
                        piece.player.captures += 1

                    def start_reverse_animation():
                        if reverse_steps:
                            try:
                                self.animate_piece_move(other_piece, reverse_steps, on_complete=lambda: fade_effect(other_piece, times=6, delay=60, on_end=finish_capture_animation), speed_delay=6)
                            except Exception:
                                finish_capture_animation()
                        else:
                            finish_capture_animation()

                    start_reverse_animation()
                    # We handled a capture; return to avoid double-capture
                    return
    
    def next_turn(self):
        """Move to next player's turn"""
        self.current_player_idx = (self.current_player_idx + 1) % len(self.players)
        self.dice_value = 0
        self.update_current_player_display()
        # Reset AI acting flag
        self._ai_acting = False

        # If next player is AI, start their turn automatically
        next_player = self.players[self.current_player_idx]
        if next_player.is_ai:
            self.update_status(f"Turno IA: {next_player.name}")
            # Small delay so UI updates
            self.root.after(800, self.ai_play_turn)
        else:
            self.roll_button.config(state='normal')
            self.update_status("Roll the dice!")

    def show_theme_selector(self, parent=None):
        win = tk.Toplevel(self.root)
        win.title("Cambiar tema")
        win.configure(bg=COLORS['BG_LIGHT'])
        win.geometry("340x320")
        win.transient(self.root)
        win.grab_set()
        tk.Label(win, text="Elegir tema", font=('Arial', 18, 'bold'), bg=COLORS['BG_LIGHT'], fg=COLORS['WHITE']).pack(pady=12)
        themes = ["classic", "wood", "neon"]
        for t in themes:
            btn = tk.Button(win, text=t.capitalize(), font=('Arial', 14), width=16,
                            command=lambda tn=t: [self.set_theme(tn), win.destroy()])
            btn.pack(pady=8)
        self.modern_button(win, "Cancelar", win.destroy).pack(pady=10)

    def set_theme(self, theme_name):
        self.config['theme'] = theme_name
        self.save_config()
        self.theme_image = None
        self.theme_colors = THEME_COLORS.get(theme_name, COLORS)

        # Initialize piece colors if not present
        if 'piece_colors' not in self.config:
            self.config['piece_colors'] = {
                'RED': COLORS['RED'],
                'GREEN': COLORS['GREEN'],
                'YELLOW': COLORS['YELLOW'],
                'BLUE': COLORS['BLUE']
            }
        self.piece_colors = self.config['piece_colors']

        theme_path = os.path.join(os.path.dirname(__file__), 'themes', f'{theme_name}.png')
        if os.path.exists(theme_path):
            try:
                img = Image.open(theme_path).resize((BOARD_SIZE, BOARD_SIZE))
                self.theme_image = ImageTk.PhotoImage(img)
            except Exception:
                self.theme_image = None
        # No reproducimos archivos MP3 para fondo (winsound usa sonidos del sistema)
        self.draw_board()

    def play_background_music(self, bg_file):
        """Reproduce la música de fondo en un bucle"""
        # Background music via external files is not supported in this build.
        # Keep this method for compatibility; it's a no-op.
        return

    def on_exit(self):
        if hasattr(self, 'sound_manager'):
            self.sound_manager.stop_all()
        self.root.destroy()
    
    def add_to_ranking(self, color):
        """Add a win to the ranking file (ranking.json)."""
        try:
            path = os.path.join(os.path.dirname(__file__), 'ranking.json')
            data = []
            if os.path.exists(path):
                with open(path, 'r', encoding='utf-8') as f:
                    try:
                        data = json.load(f)
                    except Exception:
                        data = []
            # Find the winner player
            winner = next((p for p in self.players if p.color == color), None)
            coins = winner.coins if winner else 0
            entry = {'winner': color, 'timestamp': __import__('time').time(), 'coins': coins}
            data.append(entry)
            # keep only last 50
            data = data[-50:]
            with open(path, 'w', encoding='utf-8') as f:
                json.dump(data, f, indent=2, ensure_ascii=False)
        except Exception as e:
            print(f"Warning: could not save ranking: {e}")

    def show_ranking(self):
        """Show a ranking dialog with recent winners and coins."""
        try:
            path = os.path.join(os.path.dirname(__file__), 'ranking.json')
            entries = []
            if os.path.exists(path):
                with open(path, 'r', encoding='utf-8') as f:
                    try:
                        entries = json.load(f)
                    except Exception:
                        entries = []
            if not entries:
                messagebox.showinfo('Ranking', 'No hay registros aún.')
                return
            # Build display text - show last 10 winners with coins
            text_lines = []
            import time
            for e in entries[-10:][::-1]:
                ts = e.get('timestamp', 0)
                tstr = time.strftime('%Y-%m-%d %H:%M:%S', time.localtime(ts)) if ts else '---'
                coins = e.get('coins', 0)
                text_lines.append(f"{tstr} - {e.get('winner')} ({coins} coins)")
            messagebox.showinfo('Ranking - Últimos ganadores', '\n'.join(text_lines))
        except Exception as e:
            messagebox.showerror('Ranking', f'Error mostrando ranking: {e}')

    def save_game(self):
        """Save the current game state to savegame.json"""
        game_state = {
            'players': [],
            'current_player_idx': self.current_player_idx,
            'dice_value': self.dice_value,
            'game_started': self.game_started,
            'players_config': self.players_config,
            'config': self.config
        }

        for player in self.players:
            player_data = {
                'color': player.color,
                'is_ai': player.is_ai,
                'name': player.name,
                'avatar_path': player.avatar_path,
                'coins': player.coins,
                'pieces': []
            }
            for piece in player.pieces:
                piece_data = {
                    'piece_id': piece.piece_id,
                    'position': piece.position,
                    'is_at_home': piece.is_at_home,
                    'is_finished': piece.is_finished
                }
                player_data['pieces'].append(piece_data)
            game_state['players'].append(player_data)

        save_path = os.path.join(os.path.dirname(__file__), 'savegame.json')
        try:
            with open(save_path, 'w', encoding='utf-8') as f:
                json.dump(game_state, f, indent=2, ensure_ascii=False)
            messagebox.showinfo("Guardar partida", "Partida guardada exitosamente.")
        except Exception as e:
            messagebox.showerror("Error", f"No se pudo guardar la partida: {e}")

    def load_game(self):
        """Load the game state from savegame.json"""
        save_path = os.path.join(os.path.dirname(__file__), 'savegame.json')
        if not os.path.exists(save_path):
            messagebox.showinfo("Cargar partida", "No hay partida guardada.")
            return

        try:
            with open(save_path, 'r', encoding='utf-8') as f:
                game_state = json.load(f)

            # Restore players
            self.players = []
            for player_data in game_state['players']:
                player = Player(player_data['color'], is_ai=player_data['is_ai'], name=player_data['name'], avatar_path=player_data['avatar_path'])
                player.coins = player_data.get('coins', 0)
                for i, piece_data in enumerate(player_data['pieces']):
                    piece = player.pieces[i]
                    piece.position = piece_data['position']
                    piece.is_at_home = piece_data['is_at_home']
                    piece.is_finished = piece_data['is_finished']
                    piece.canvas_id = None
                    piece.text_id = None
                self.players.append(player)

            self.current_player_idx = game_state['current_player_idx']
            self.dice_value = game_state['dice_value']
            self.game_started = game_state['game_started']
            self.players_config = game_state['players_config']
            self.config = game_state['config']

            # Update theme and animation
            self.theme_colors = THEME_COLORS.get(self.config.get('theme', 'classic'), COLORS)
            global ANIMATION_DELAY
            if self.config.get('animation_fast', False):
                ANIMATION_DELAY = 6
            else:
                ANIMATION_DELAY = 12

            # Update UI
            self.update_current_player_display()
            self.draw_board()
            if self.game_started:
                self.roll_button.config(state='normal')
                self.update_status("Partida cargada. Roll the dice!")
            else:
                self.update_status("Partida cargada.")

        except Exception as e:
            messagebox.showerror("Error", f"No se pudo cargar la partida: {e}")

    def show_avatar_preview(self, parent=None):
        """Show avatar preview window"""
        win = tk.Toplevel(parent or self.root)
        win.title("Vista de Avatares")
        win.configure(bg=COLORS['BG_LIGHT'])
        win.geometry("400x300")
        win.transient(parent or self.root)
        win.grab_set()

        tk.Label(win, text="Avatares de Jugadores", font=('Arial', 16, 'bold'), bg=COLORS['BG_LIGHT'], fg=COLORS['WHITE']).pack(pady=10)

        if self.players:
            for player in self.players:
                frame = tk.Frame(win, bg=COLORS['BG_LIGHT'])
                frame.pack(pady=5)
                tk.Label(frame, text=f"{player.name} ({player.color})", bg=COLORS['BG_LIGHT'], fg=COLORS[player.color]).pack(side='left')
                if player.avatar_path:
                    try:
                        img = Image.open(player.avatar_path).convert('RGBA')
                        img.thumbnail((50, 50))
                        tkimg = ImageTk.PhotoImage(img)
                        lbl = tk.Label(frame, bg=COLORS['BG_LIGHT'])
                        lbl.configure(image=tkimg)
                        lbl.image = tkimg
                        lbl.pack(side='left', padx=10)
                    except Exception:
                        tk.Label(frame, text="No avatar", bg=COLORS['BG_LIGHT'], fg=COLORS['WHITE']).pack(side='left', padx=10)
                else:
                    tk.Label(frame, text="No avatar", bg=COLORS['BG_LIGHT'], fg=COLORS['WHITE']).pack(side='left', padx=10)
        else:
            tk.Label(win, text="No hay jugadores", bg=COLORS['BG_LIGHT'], fg=COLORS['WHITE']).pack()

        self.modern_button(win, "Cerrar", win.destroy).pack(pady=10)

    def show_piece_preview(self, parent=None):
        """Show piece preview window"""
        win = tk.Toplevel(parent or self.root)
        win.title("Vista de Fichas")
        win.configure(bg=COLORS['BG_LIGHT'])
        win.geometry("500x400")
        win.transient(parent or self.root)
        win.grab_set()

        tk.Label(win, text="🎯 Fichas de Juego", font=('Arial', 18, 'bold'), bg=COLORS['BG_LIGHT'], fg=COLORS['WHITE']).pack(pady=10)

        # Main canvas for pieces
        canvas = tk.Canvas(win, width=450, height=250, bg=COLORS['WHITE'])
        canvas.pack(pady=10)

        # Draw sample pieces with different shapes and colors
        shapes = ['round', 'square', 'triangle']
        colors = ['RED', 'GREEN', 'YELLOW', 'BLUE']

        # Get custom colors
        piece_colors = self.config.get('piece_colors', {
            'RED': COLORS['RED'],
            'GREEN': COLORS['GREEN'],
            'YELLOW': COLORS['YELLOW'],
            'BLUE': COLORS['BLUE']
        })

        for shape_idx, shape in enumerate(shapes):
            y_offset = 60 + shape_idx * 60

            # Shape label
            canvas.create_text(30, y_offset, text=f"{shape.capitalize()}:",
                             font=('Arial', 12, 'bold'), fill=COLORS['BLACK'])

            for color_idx, color in enumerate(colors):
                x = 80 + color_idx * 80
                piece_color = piece_colors.get(color, COLORS[color])

                if shape == 'round':
                    # Circular piece
                    canvas.create_oval(x-15, y_offset-15, x+15, y_offset+15,
                                     fill=piece_color, outline=COLORS['BLACK'], width=2)
                elif shape == 'square':
                    # Square piece
                    canvas.create_rectangle(x-15, y_offset-15, x+15, y_offset+15,
                                          fill=piece_color, outline=COLORS['BLACK'], width=2)
                elif shape == 'triangle':
                    # Triangular piece
                    canvas.create_polygon(x, y_offset-15,  # Top point
                                        x-15, y_offset+15,  # Bottom left
                                        x+15, y_offset+15,  # Bottom right
                                        fill=piece_color, outline=COLORS['BLACK'], width=2)

                # Number label
                canvas.create_text(x, y_offset, text=str(color_idx+1),
                                 font=('Arial', 10, 'bold'), fill=COLORS['WHITE'])

        # Color legend
        legend_frame = tk.Frame(win, bg=COLORS['BG_LIGHT'])
        legend_frame.pack(pady=10, fill='x', padx=20)

        tk.Label(legend_frame, text="Colores personalizados:", font=('Arial', 12, 'bold'),
                 bg=COLORS['BG_LIGHT'], fg=COLORS['WHITE']).pack(anchor='w')

        for color in colors:
            color_frame = tk.Frame(legend_frame, bg=COLORS['BG_LIGHT'])
            color_frame.pack(anchor='w', pady=2)

            piece_color = piece_colors.get(color, COLORS[color])
            color_canvas = tk.Canvas(color_frame, width=20, height=20, bg=COLORS['BG_LIGHT'], highlightthickness=0)
            color_canvas.pack(side='left', padx=5)
            color_canvas.create_oval(2, 2, 18, 18, fill=piece_color, outline=COLORS['BLACK'], width=1)

            tk.Label(color_frame, text=f"{color}: {piece_color}",
                    bg=COLORS['BG_LIGHT'], fg=COLORS['WHITE'], font=('Arial', 10)).pack(side='left')

        self.modern_button(win, "Cerrar", win.destroy).pack(pady=10)

    def show_board_preview(self, parent=None):
        """Show board preview window"""
        win = tk.Toplevel(parent or self.root)
        win.title("Vista de Tablero")
        win.configure(bg=COLORS['BG_LIGHT'])
        win.geometry("400x300")
        win.transient(parent or self.root)
        win.grab_set()

        tk.Label(win, text="Vista Previa del Tablero", font=('Arial', 16, 'bold'), bg=COLORS['BG_LIGHT'], fg=COLORS['WHITE']).pack(pady=10)

        canvas = tk.Canvas(win, width=300, height=200, bg=COLORS['WHITE'])
        canvas.pack(pady=10)

        # Draw a small board preview
        cell_size = 20
        for x in range(15):
            for y in range(15):
                if (x, y) in [(7,7)]:
                    canvas.create_rectangle(x*cell_size, y*cell_size, x*cell_size+cell_size, y*cell_size+cell_size, fill='#FFD700')
                elif (x, y) in HOME_POSITIONS['RED']:
                    canvas.create_rectangle(x*cell_size, y*cell_size, x*cell_size+cell_size, y*cell_size+cell_size, fill=COLORS['RED'])
                elif (x, y) in HOME_POSITIONS['GREEN']:
                    canvas.create_rectangle(x*cell_size, y*cell_size, x*cell_size+cell_size, y*cell_size+cell_size, fill=COLORS['GREEN'])
                elif (x, y) in HOME_POSITIONS['YELLOW']:
                    canvas.create_rectangle(x*cell_size, y*cell_size, x*cell_size+cell_size, y*cell_size+cell_size, fill=COLORS['YELLOW'])
                elif (x, y) in HOME_POSITIONS['BLUE']:
                    canvas.create_rectangle(x*cell_size, y*cell_size, x*cell_size+cell_size, y*cell_size+cell_size, fill=COLORS['BLUE'])
                else:
                    canvas.create_rectangle(x*cell_size, y*cell_size, x*cell_size+cell_size, y*cell_size+cell_size, fill=COLORS['WHITE'], outline=COLORS['BLACK'])

        self.modern_button(win, "Cerrar", win.destroy).pack(pady=10)

    def show_style_preview(self, parent=None):
        """Show style preview window"""
        win = tk.Toplevel(parent or self.root)
        win.title("Vista de Estilos")
        win.configure(bg=COLORS['BG_LIGHT'])
        win.geometry("400x300")
        win.transient(parent or self.root)
        win.grab_set()

        tk.Label(win, text="Estilos Disponibles", font=('Arial', 16, 'bold'), bg=COLORS['BG_LIGHT'], fg=COLORS['WHITE']).pack(pady=10)

        canvas = tk.Canvas(win, width=300, height=150, bg=COLORS['BG_LIGHT'])
        canvas.pack(pady=10)

        # Show theme previews
        themes = ['classic', 'wood', 'neon', 'minimal', 'halloween', 'space', 'tropical', 'winter']
        for i, theme in enumerate(themes):
            x = 20 + i * 35
            y = 50
            theme_colors = THEME_COLORS.get(theme, COLORS)
            canvas.create_rectangle(x, y, x+30, y+30, fill=theme_colors.get('BG_LIGHT', COLORS['BG_LIGHT']), outline=COLORS['BLACK'])
            canvas.create_text(x+15, y+45, text=theme.capitalize(), font=('Arial', 8))

        self.modern_button(win, "Cerrar", win.destroy).pack(pady=10)
# Función main: Punto de entrada principal del programa.
# - Crea la ventana principal de Tkinter y instancia la clase LudoGame.
# - Inicia el bucle principal de la aplicación.

def main():
    """Main entry point"""
    root = tk.Tk()
    root.withdraw()  # Ocultar la ventana principal inicialmente

    def start_ludo(username):
        """Función callback que se ejecuta después del login exitoso"""
        root.deiconify()  # Mostrar la ventana principal
        game = LudoGame(root, username=username)
        # El mainloop ya está activo, no necesitamos iniciarlo de nuevo

    # Mostrar ventana de login primero
    LoginWindow(root, start_ludo)

    # Iniciar el bucle principal de la aplicación
    root.mainloop()

if __name__ == "__main__":
    main()

# Fin del archivo: Este es el final del código del juego de Ludo.
# - El programa se ejecuta llamando a main() cuando se corre directamente.
# - Para más detalles sobre el funcionamiento, consulta los comentarios en cada sección.
