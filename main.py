#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
LUDO - Juego completo en Kivy
Desarrollado con Python y Kivy
"""

from kivy.app import App
from kivy.uix.screenmanager import ScreenManager, Screen
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.gridlayout import GridLayout
from kivy.uix.button import Button
from kivy.uix.label import Label
from kivy.uix.textinput import TextInput
from kivy.uix.image import Image
from kivy.uix.widget import Widget
from kivy.graphics import Color, Rectangle, Ellipse, Line
from kivy.clock import Clock
from kivy.core.window import Window
from kivy.uix.popup import Popup
from kivy.uix.spinner import Spinner
import random
import math

# Configuración de la ventana
Window.size = (1000, 700)
Window.clearcolor = (0.1, 0.1, 0.2, 1)

class MainMenuScreen(Screen):
    """Pantalla del menú principal"""
    
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.setup_ui()
    
    def setup_ui(self):
        layout = BoxLayout(orientation='vertical', padding=20, spacing=20)
        
        # Título
        title = Label(
            text='LUDO',
            font_size=48,
            bold=True,
            color=(1, 1, 1, 1),
            size_hint_y=0.2
        )
        layout.add_widget(title)
        
        # Configuración de jugadores
        config_layout = BoxLayout(orientation='vertical', spacing=10, size_hint_y=0.6)
        
        # Número de jugadores
        players_label = Label(text='Número de jugadores:', font_size=20, color=(1, 1, 1, 1))
        config_layout.add_widget(players_label)
        
        self.players_spinner = Spinner(
            text='2',
            values=['2', '3', '4'],
            size_hint_y=0.1
        )
        config_layout.add_widget(self.players_spinner)
        
        # Nombres de jugadores
        self.player_inputs = []
        for i in range(4):
            player_layout = BoxLayout(orientation='horizontal', size_hint_y=0.1)
            
            color_label = Label(
                text=f'Jugador {i+1}:',
                font_size=16,
                color=(1, 1, 1, 1),
                size_hint_x=0.3
            )
            
            name_input = TextInput(
                hint_text=f'Nombre del jugador {i+1}',
                multiline=False,
                size_hint_x=0.4
            )
            
            color_spinner = Spinner(
                text=['Rojo', 'Verde', 'Amarillo', 'Azul'][i],
                values=['Rojo', 'Verde', 'Amarillo', 'Azul'],
                size_hint_x=0.3
            )
            
            player_layout.add_widget(color_label)
            player_layout.add_widget(name_input)
            player_layout.add_widget(color_spinner)
            
            self.player_inputs.append((name_input, color_spinner))
            config_layout.add_widget(player_layout)
        
        layout.add_widget(config_layout)
        
        # Botón iniciar
        start_button = Button(
            text='INICIAR PARTIDA',
            font_size=24,
            bold=True,
            background_color=(0.2, 0.8, 0.2, 1),
            size_hint_y=0.15
        )
        start_button.bind(on_press=self.start_game)
        layout.add_widget(start_button)
        
        self.add_widget(layout)
    
    def start_game(self, instance):
        """Inicia el juego con la configuración seleccionada"""
        num_players = int(self.players_spinner.text)
        players = []
        
        for i in range(num_players):
            name = self.player_inputs[i][0].text or f'Jugador {i+1}'
            color = self.player_inputs[i][1].text
            players.append({'name': name, 'color': color})
        
        # Cambiar a la pantalla del juego
        game_screen = self.manager.get_screen('game')
        game_screen.setup_game(players)
        self.manager.current = 'game'

class GameScreen(Screen):
    """Pantalla principal del juego"""
    
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.players = []
        self.current_player = 0
        self.dice_value = 0
        self.game_board = None
        self.setup_ui()
    
    def setup_ui(self):
        # Layout principal
        main_layout = BoxLayout(orientation='horizontal', padding=10, spacing=10)
        
        # Panel izquierdo (información del juego)
        left_panel = BoxLayout(orientation='vertical', size_hint_x=0.25, spacing=10)
        
        # Información del jugador actual
        self.current_player_label = Label(
            text='Jugador actual:',
            font_size=18,
            bold=True,
            color=(1, 1, 1, 1)
        )
        left_panel.add_widget(self.current_player_label)
        
        # Dado
        self.dice_label = Label(
            text='Dado: 0',
            font_size=24,
            bold=True,
            color=(1, 1, 1, 1)
        )
        left_panel.add_widget(self.dice_label)
        
        # Botón lanzar dado
        self.dice_button = Button(
            text='LANZAR DADO',
            font_size=16,
            bold=True,
            background_color=(0.8, 0.2, 0.2, 1),
            size_hint_y=0.1
        )
        self.dice_button.bind(on_press=self.roll_dice)
        left_panel.add_widget(self.dice_button)
        
        # Información de fichas
        self.pieces_info = Label(
            text='Fichas en casa: 4\nFichas en juego: 0',
            font_size=14,
            color=(1, 1, 1, 1),
            text_size=(None, None),
            halign='left'
        )
        left_panel.add_widget(self.pieces_info)
        
        # Botón pasar turno
        self.pass_button = Button(
            text='PASAR TURNO',
            font_size=16,
            bold=True,
            background_color=(0.6, 0.6, 0.6, 1),
            size_hint_y=0.1
        )
        self.pass_button.bind(on_press=self.pass_turn)
        left_panel.add_widget(self.pass_button)
        
        # Botón menú principal
        menu_button = Button(
            text='MENÚ PRINCIPAL',
            font_size=14,
            background_color=(0.4, 0.4, 0.4, 1),
            size_hint_y=0.1
        )
        menu_button.bind(on_press=self.back_to_menu)
        left_panel.add_widget(menu_button)
        
        main_layout.add_widget(left_panel)
        
        # Tablero del juego
        self.game_board = LudoBoard(size_hint_x=0.75)
        main_layout.add_widget(self.game_board)
        
        self.add_widget(main_layout)
    
    def setup_game(self, players):
        """Configura el juego con los jugadores dados"""
        self.players = players
        self.current_player = 0
        self.dice_value = 0
        self.update_ui()
        self.game_board.setup_board(players)
    
    def update_ui(self):
        """Actualiza la interfaz de usuario"""
        if self.players:
            current = self.players[self.current_player]
            self.current_player_label.text = f'Jugador actual: {current["name"]} ({current["color"]})'
            self.dice_label.text = f'Dado: {self.dice_value}'
    
    def roll_dice(self, instance):
        """Lanza el dado"""
        self.dice_value = random.randint(1, 6)
        self.update_ui()
        # Aquí se implementaría la lógica de movimiento
    
    def pass_turn(self, instance):
        """Pasa el turno al siguiente jugador"""
        self.current_player = (self.current_player + 1) % len(self.players)
        self.dice_value = 0
        self.update_ui()
    
    def back_to_menu(self, instance):
        """Regresa al menú principal"""
        self.manager.current = 'menu'

class LudoBoard(Widget):
    """Tablero del juego Ludo"""
    
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.cell_size = 0
        self.grid_size = 15
        self.players = []
        self.pieces = {}  # Diccionario para almacenar las fichas
        
        # Colores del juego
        self.colors = {
            'Rojo': (0.9, 0.2, 0.2, 1),
            'Verde': (0.2, 0.8, 0.2, 1),
            'Amarillo': (0.9, 0.9, 0.2, 1),
            'Azul': (0.2, 0.2, 0.9, 1)
        }
        
        # Recorridos para cada color
        self.paths = {
            'Rojo': [(6,1),(6,2),(6,3),(6,4),(6,5),(5,6),(4,6),(3,6),(2,6),(1,6),(0,6),(0,7),(0,8),(1,8),(2,8),(3,8),(4,8),(5,8),(6,9),(6,10),(6,11),(6,12),(6,13),(6,14),(7,14),(8,14),(8,13),(8,12),(8,11),(8,10),(8,9),(9,8),(10,8),(11,8),(12,8),(13,8),(14,8),(14,7),(14,6),(13,6),(12,6),(11,6),(10,6),(9,6),(8,5),(8,4),(8,3),(8,2),(8,1),(8,0),(7,0),(7,1),(7,2),(7,3),(7,4),(7,5),(7,6)],
            'Verde': [(1,8),(2,8),(3,8),(4,8),(5,8),(6,9),(6,10),(6,11),(6,12),(6,13),(6,14),(7,14),(8,14),(8,13),(8,12),(8,11),(8,10),(8,9),(9,8),(10,8),(11,8),(12,8),(13,8),(14,8),(14,7),(14,6),(13,6),(12,6),(11,6),(10,6),(9,6),(8,5),(8,4),(8,3),(8,2),(8,1),(8,0),(7,0),(6,0),(6,1),(6,2),(6,3),(6,4),(6,5),(5,6),(4,6),(3,6),(2,6),(1,6),(0,6),(0,7),(1,7),(2,7),(3,7),(4,7),(5,7),(6,7)],
            'Amarillo': [(8,13),(8,12),(8,11),(8,10),(8,9),(9,8),(10,8),(11,8),(12,8),(13,8),(14,8),(14,7),(14,6),(13,6),(12,6),(11,6),(10,6),(9,6),(8,5),(8,4),(8,3),(8,2),(8,1),(8,0),(7,0),(6,0),(6,1),(6,2),(6,3),(6,4),(6,5),(5,6),(4,6),(3,6),(2,6),(1,6),(0,6),(0,7),(0,8),(1,8),(2,8),(3,8),(4,8),(5,8),(6,9),(6,10),(6,11),(6,12),(6,13),(6,14),(7,14),(7,13),(7,12),(7,11),(7,10),(7,9),(7,8)],
            'Azul': [(13,6),(12,6),(11,6),(10,6),(9,6),(8,5),(8,4),(8,3),(8,2),(8,1),(8,0),(7,0),(6,0),(6,1),(6,2),(6,3),(6,4),(6,5),(5,6),(4,6),(3,6),(2,6),(1,6),(0,6),(0,7),(0,8),(1,8),(2,8),(3,8),(4,8),(5,8),(6,9),(6,10),(6,11),(6,12),(6,13),(6,14),(7,14),(8,14),(8,13),(8,12),(8,11),(8,10),(8,9),(9,8),(10,8),(11,8),(12,8),(13,8),(14,8),(14,7),(13,7),(12,7),(11,7),(10,7),(9,7),(8,7)]
        }
        
        # Casillas de salida
        self.start_positions = {
            'Rojo': (6, 1),
            'Verde': (1, 8),
            'Amarillo': (8, 13),
            'Azul': (13, 6)
        }
        
        # Casillas seguras
        self.safe_positions = [
            (6, 4), (3, 8), (8, 10), (12, 8),
            (8, 2), (2, 6), (6, 12), (10, 6)
        ]
        
        # Zonas base (esquinas)
        self.base_zones = {
            'Rojo': (0, 0, 6, 6),      # Esquina superior izquierda
            'Verde': (0, 9, 6, 15),    # Esquina superior derecha
            'Amarillo': (9, 9, 15, 15), # Esquina inferior derecha
            'Azul': (9, 0, 15, 6)      # Esquina inferior izquierda
        }
        
        # Centro del tablero
        self.center_zone = (6, 6, 9, 9)
        
        self.bind(size=self.on_size)
        self.bind(pos=self.on_pos)
    
    def on_size(self, *args):
        """Se ejecuta cuando cambia el tamaño del widget"""
        self.cell_size = min(self.width, self.height) / self.grid_size
        self.draw_board()
    
    def on_pos(self, *args):
        """Se ejecuta cuando cambia la posición del widget"""
        self.draw_board()
    
    def setup_board(self, players):
        """Configura el tablero con los jugadores"""
        self.players = players
        self.pieces = {}
        
        # Inicializar fichas para cada jugador
        for i, player in enumerate(players):
            color = player['color']
            self.pieces[color] = []
            for j in range(4):  # 4 fichas por jugador
                self.pieces[color].append({
                    'id': j,
                    'position': None,  # None = en casa
                    'path_position': -1,  # Posición en el recorrido
                    'in_home': True
                })
        
        self.draw_board()
    
    def draw_board(self):
        """Dibuja el tablero completo"""
        if not self.canvas or not self.players:
            return
        
        self.canvas.clear()
        
        with self.canvas:
            # Fondo del tablero
            Color(0.95, 0.95, 0.95, 1)
            Rectangle(pos=self.pos, size=self.size)
            
            # Dibujar cuadrícula
            self.draw_grid()
            
            # Dibujar zonas base
            self.draw_base_zones()
            
            # Dibujar centro
            self.draw_center()
            
            # Dibujar recorridos
            self.draw_paths()
            
            # Dibujar casillas seguras
            self.draw_safe_positions()
            
            # Dibujar fichas
            self.draw_pieces()
    
    def draw_grid(self):
        """Dibuja la cuadrícula del tablero"""
        Color(0.8, 0.8, 0.8, 1)
        for i in range(self.grid_size + 1):
            x = self.x + i * self.cell_size
            y = self.y + i * self.cell_size
            
            # Líneas verticales
            Line(points=[x, self.y, x, self.y + self.height], width=1)
            # Líneas horizontales
            Line(points=[self.x, y, self.x + self.width, y], width=1)
    
    def draw_base_zones(self):
        """Dibuja las zonas base de cada color"""
        for color, (x1, y1, x2, y2) in self.base_zones.items():
            if color in [p['color'] for p in self.players]:
                Color(*self.colors[color], 0.3)  # Color con transparencia
                Rectangle(
                    pos=(self.x + x1 * self.cell_size, self.y + y1 * self.cell_size),
                    size=((x2 - x1) * self.cell_size, (y2 - y1) * self.cell_size)
                )
    
    def draw_center(self):
        """Dibuja el centro del tablero"""
        x1, y1, x2, y2 = self.center_zone
        Color(0.9, 0.9, 0.9, 1)
        Rectangle(
            pos=(self.x + x1 * self.cell_size, self.y + y1 * self.cell_size),
            size=((x2 - x1) * self.cell_size, (y2 - y1) * self.cell_size)
        )
    
    def draw_paths(self):
        """Dibuja los recorridos de cada color"""
        for color, path in self.paths.items():
            if color in [p['color'] for p in self.players]:
                Color(*self.colors[color], 0.2)
                for row, col in path:
                    x = self.x + col * self.cell_size
                    y = self.y + row * self.cell_size
                    Rectangle(
                        pos=(x + 2, y + 2),
                        size=(self.cell_size - 4, self.cell_size - 4)
                    )
    
    def draw_safe_positions(self):
        """Dibuja las casillas seguras"""
        Color(0.6, 0.2, 0.8, 0.5)
        for row, col in self.safe_positions:
            x = self.x + col * self.cell_size
            y = self.y + row * self.cell_size
            Rectangle(
                pos=(x + 4, y + 4),
                size=(self.cell_size - 8, self.cell_size - 8)
            )
    
    def draw_pieces(self):
        """Dibuja las fichas de los jugadores"""
        for color, pieces in self.pieces.items():
            for piece in pieces:
                if piece['in_home']:
                    # Dibujar en la zona base
                    self.draw_piece_in_base(color, piece['id'])
                else:
                    # Dibujar en el tablero
                    self.draw_piece_on_board(color, piece)
    
    def draw_piece_in_base(self, color, piece_id):
        """Dibuja una ficha en su zona base"""
        base_zone = self.base_zones[color]
        x1, y1, x2, y2 = base_zone
        
        # Calcular posición dentro de la zona base
        positions = [
            (x1 + 1, y1 + 1), (x1 + 4, y1 + 1),
            (x1 + 1, y1 + 4), (x1 + 4, y1 + 4)
        ]
        
        if piece_id < len(positions):
            row, col = positions[piece_id]
            x = self.x + col * self.cell_size
            y = self.y + row * self.cell_size
            
            Color(*self.colors[color])
            Ellipse(
                pos=(x + 4, y + 4),
                size=(self.cell_size - 8, self.cell_size - 8)
            )
    
    def draw_piece_on_board(self, color, piece):
        """Dibuja una ficha en el tablero"""
        if piece['path_position'] >= 0 and piece['path_position'] < len(self.paths[color]):
            row, col = self.paths[color][piece['path_position']]
            x = self.x + col * self.cell_size
            y = self.y + row * self.cell_size
            
            Color(*self.colors[color])
            Ellipse(
                pos=(x + 4, y + 4),
                size=(self.cell_size - 8, self.cell_size - 8)
            )

class LudoApp(App):
    """Aplicación principal del juego Ludo"""
    
    def build(self):
        # Configurar el administrador de pantallas
        sm = ScreenManager()
        
        # Crear pantallas
        menu_screen = MainMenuScreen(name='menu')
        game_screen = GameScreen(name='game')
        
        # Agregar pantallas
        sm.add_widget(menu_screen)
        sm.add_widget(game_screen)
        
        # Establecer pantalla inicial
        sm.current = 'menu'
        
        return sm

if __name__ == '__main__':
    LudoApp().run()
