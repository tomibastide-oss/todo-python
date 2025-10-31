#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Creador de imagen de fondo para el tablero de Ludo usando Kivy
Genera una imagen PNG del tablero clásico de Ludo
"""

from kivy.app import App
from kivy.uix.widget import Widget
from kivy.graphics import Color, Rectangle, Line, Ellipse
from kivy.core.window import Window
from kivy.clock import Clock
import os

class BoardCreator(Widget):
    """Widget para crear la imagen del tablero"""
    
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.board_size = 600
        self.cell_size = self.board_size // 15
        self.margin = 20
        
        # Colores
        self.colors = {
            'red': (0.9, 0.2, 0.2, 1),
            'green': (0.2, 0.8, 0.2, 1),
            'yellow': (0.9, 0.9, 0.2, 1),
            'blue': (0.2, 0.2, 0.9, 1),
            'white': (1, 1, 1, 1),
            'gray': (0.7, 0.7, 0.7, 1),
            'purple': (0.6, 0.2, 0.8, 1)
        }
        
        # Programar la creación de la imagen
        Clock.schedule_once(self.create_board, 0.1)
    
    def create_board(self, dt):
        """Crea el tablero visual"""
        with self.canvas:
            # Fondo blanco
            Color(*self.colors['white'])
            Rectangle(pos=(0, 0), size=(self.board_size + 2*self.margin, self.board_size + 2*self.margin))
            
            # Dibujar cuadrícula
            Color(*self.colors['gray'])
            for i in range(16):
                x = self.margin + i * self.cell_size
                y = self.margin + i * self.cell_size
                
                # Líneas verticales
                Line(points=[x, self.margin, x, self.margin + self.board_size], width=1)
                # Líneas horizontales
                Line(points=[self.margin, y, self.margin + self.board_size, y], width=1)
            
            # Dibujar zonas base
            self.draw_base_zones()
            
            # Dibujar centro
            self.draw_center()
            
            # Dibujar casillas seguras
            self.draw_safe_positions()
            
            # Dibujar recorridos
            self.draw_paths()
            
            # Dibujar fichas en las zonas base
            self.draw_base_pieces()
        
        # Programar guardado de imagen
        Clock.schedule_once(self.save_image, 1.0)
    
    def draw_base_zones(self):
        """Dibuja las zonas base de cada color"""
        base_zones = {
            'green': (0, 0, 6, 6),      # Superior izquierda
            'yellow': (0, 9, 6, 15),    # Superior derecha
            'red': (9, 9, 15, 15),      # Inferior derecha
            'blue': (9, 0, 15, 6)      # Inferior izquierda
        }
        
        for color_name, (x1, y1, x2, y2) in base_zones.items():
            Color(*self.colors[color_name])
            x = self.margin + x1 * self.cell_size
            y = self.margin + y1 * self.cell_size
            width = (x2 - x1) * self.cell_size
            height = (y2 - y1) * self.cell_size
            
            Rectangle(pos=(x, y), size=(width, height))
    
    def draw_center(self):
        """Dibuja el centro del tablero"""
        Color(*self.colors['white'])
        center_x = self.margin + 6 * self.cell_size
        center_y = self.margin + 6 * self.cell_size
        center_size = 3 * self.cell_size
        
        Rectangle(pos=(center_x, center_y), size=(center_size, center_size))
    
    def draw_safe_positions(self):
        """Dibuja las casillas seguras"""
        Color(*self.colors['purple'])
        safe_positions = [(1, 6), (6, 13), (13, 8), (8, 1)]
        
        for row, col in safe_positions:
            x = self.margin + col * self.cell_size
            y = self.margin + row * self.cell_size
            Rectangle(pos=(x + 4, y + 4), size=(self.cell_size - 8, self.cell_size - 8))
    
    def draw_paths(self):
        """Dibuja los recorridos de cada color"""
        paths = {
            'red': [(7,13), (7,12), (7,11), (7,10), (7,9), (7,8), (6,8), (5,8), (4,8), (3,8), (2,8), (1,8),
                    (1,7), (2,7), (3,7), (4,7), (5,7), (6,7), (7,6), (7,5), (7,4), (7,3), (7,2), (7,1),
                    (8,1), (8,2), (8,3), (8,4), (8,5), (8,6), (9,6), (10,6), (11,6), (12,6), (13,6), (13,7),
                    (12,7), (11,7), (10,7), (9,7), (8,7), (8,8), (8,9), (8,10), (8,11), (8,12), (8,13)],
            'green': [(1,7), (2,7), (3,7), (4,7), (5,7), (6,7), (7,6), (7,5), (7,4), (7,3), (7,2), (7,1),
                      (8,1), (8,2), (8,3), (8,4), (8,5), (8,6), (9,6), (10,6), (11,6), (12,6), (13,6), (13,7),
                      (12,7), (11,7), (10,7), (9,7), (8,7), (7,8), (6,8), (5,8), (4,8), (3,8), (2,8), (1,8),
                      (1,9), (2,9), (3,9), (4,9), (5,9), (6,9), (7,9)],
            'yellow': [(7,1), (7,2), (7,3), (7,4), (7,5), (7,6), (8,6), (9,6), (10,6), (11,6), (12,6), (13,6),
                        (13,7), (12,7), (11,7), (10,7), (9,7), (8,7), (8,8), (8,9), (8,10), (8,11), (8,12), (8,13),
                        (7,13), (7,12), (7,11), (7,10), (7,9), (6,9), (5,9), (4,9), (3,9), (2,9), (1,9), (1,8),
                        (2,8), (3,8), (4,8), (5,8), (6,8), (7,8)],
            'blue': [(13,7), (12,7), (11,7), (10,7), (9,7), (8,7), (8,8), (8,9), (8,10), (8,11), (8,12), (8,13),
                      (7,13), (7,12), (7,11), (7,10), (7,9), (6,9), (5,9), (4,9), (3,9), (2,9), (1,9), (1,8),
                      (2,8), (3,8), (4,8), (5,8), (6,8), (7,8), (7,7), (7,6), (7,5), (7,4), (7,3), (7,2),
                      (8,2), (8,3), (8,4), (8,5), (8,6), (8,7)]
        }
        
        for color_name, path in paths.items():
            Color(*self.colors[color_name], 0.3)
            for row, col in path:
                x = self.margin + col * self.cell_size
                y = self.margin + row * self.cell_size
                Rectangle(pos=(x + 2, y + 2), size=(self.cell_size - 4, self.cell_size - 4))
    
    def draw_base_pieces(self):
        """Dibuja las fichas en las zonas base"""
        base_zones = {
            'green': (0, 0, 6, 6),
            'yellow': (0, 9, 6, 15),
            'red': (9, 9, 15, 15),
            'blue': (9, 0, 15, 6)
        }
        
        for color_name, (x1, y1, x2, y2) in base_zones.items():
            Color(*self.colors[color_name])
            piece_positions = [
                (x1 + 1, y1 + 1), (x1 + 4, y1 + 1),
                (x1 + 1, y1 + 4), (x1 + 4, y1 + 4)
            ]
            
            for px, py in piece_positions:
                x = self.margin + px * self.cell_size
                y = self.margin + py * self.cell_size
                Ellipse(pos=(x + 4, y + 4), size=(self.cell_size - 8, self.cell_size - 8))
    
    def save_image(self, dt):
        """Guarda la imagen del tablero"""
        try:
            # Exportar como imagen
            self.export_to_png('fondo_ludo_tablero.png')
            print("Imagen del tablero creada: fondo_ludo_tablero.png")
        except Exception as e:
            print(f"Error al guardar imagen: {e}")
        
        # Cerrar la aplicación
        App.get_running_app().stop()

class BoardCreatorApp(App):
    """Aplicación para crear la imagen del tablero"""
    
    def build(self):
        Window.size = (640, 640)
        return BoardCreator()

if __name__ == '__main__':
    BoardCreatorApp().run()
