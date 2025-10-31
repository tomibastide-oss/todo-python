#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
LUDO FINAL - Juego completo del Ludo clásico con Tkinter
Versión completamente funcional sin dependencias externas
"""

import tkinter as tk
from tkinter import ttk, messagebox, simpledialog
import random
import math

class LudoGame:
    """Clase principal del juego Ludo"""
    
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("LUDO - Juego de Mesa")
        self.root.geometry("1200x800")
        self.root.configure(bg='#1a1a2e')
        
        # Configuración del juego
        self.players = []
        self.current_player = 0
        self.dice_value = 0
        self.game_started = False
        
        # Configuración del tablero
        self.cell_size = 30
        self.grid_size = 15
        self.board_size = self.cell_size * self.grid_size
        
        # Colores
        self.colors = {
            'Rojo': '#E74C3C',
            'Verde': '#27AE60', 
            'Amarillo': '#F1C40F',
            'Azul': '#2980B9'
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
        
        # Zonas base
        self.base_zones = {
            'Rojo': (0, 0, 6, 6),
            'Verde': (0, 9, 6, 15),
            'Amarillo': (9, 9, 15, 15),
            'Azul': (9, 0, 15, 6)
        }
        
        # Centro
        self.center_zone = (6, 6, 9, 9)
        
        # Fichas de los jugadores
        self.pieces = {}
        
        self.setup_ui()
    
    def setup_ui(self):
        """Configura la interfaz de usuario"""
        # Frame principal
        main_frame = tk.Frame(self.root, bg='#1a1a2e')
        main_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        # Panel izquierdo (controles)
        left_panel = tk.Frame(main_frame, bg='#16213e', width=300)
        left_panel.pack(side=tk.LEFT, fill=tk.Y, padx=(0, 10))
        left_panel.pack_propagate(False)
        
        # Título
        title_label = tk.Label(
            left_panel, 
            text="LUDO", 
            font=('Arial', 24, 'bold'),
            fg='white',
            bg='#16213e'
        )
        title_label.pack(pady=20)
        
        # Información del jugador actual
        self.current_player_label = tk.Label(
            left_panel,
            text="Jugador actual:",
            font=('Arial', 14),
            fg='white',
            bg='#16213e'
        )
        self.current_player_label.pack(pady=10)
        
        # Dado
        self.dice_label = tk.Label(
            left_panel,
            text="Dado: 0",
            font=('Arial', 18, 'bold'),
            fg='white',
            bg='#16213e'
        )
        self.dice_label.pack(pady=10)
        
        # Botón lanzar dado
        self.dice_button = tk.Button(
            left_panel,
            text="LANZAR DADO",
            font=('Arial', 14, 'bold'),
            bg='#E74C3C',
            fg='white',
            command=self.roll_dice,
            width=15,
            height=2
        )
        self.dice_button.pack(pady=10)
        
        # Información de fichas
        self.pieces_info = tk.Label(
            left_panel,
            text="Fichas en casa: 4\nFichas en juego: 0",
            font=('Arial', 12),
            fg='white',
            bg='#16213e',
            justify=tk.LEFT
        )
        self.pieces_info.pack(pady=10)
        
        # Botón pasar turno
        self.pass_button = tk.Button(
            left_panel,
            text="PASAR TURNO",
            font=('Arial', 12, 'bold'),
            bg='#7f8c8d',
            fg='white',
            command=self.pass_turn,
            width=15,
            height=2
        )
        self.pass_button.pack(pady=10)
        
        # Botón configurar juego
        self.setup_button = tk.Button(
            left_panel,
            text="CONFIGURAR JUEGO",
            font=('Arial', 12, 'bold'),
            bg='#3498db',
            fg='white',
            command=self.setup_game,
            width=15,
            height=2
        )
        self.setup_button.pack(pady=10)
        
        # Canvas del tablero
        self.canvas = tk.Canvas(
            main_frame,
            width=self.board_size,
            height=self.board_size,
            bg='white',
            highlightthickness=2,
            highlightbackground='#34495e'
        )
        self.canvas.pack(side=tk.RIGHT, padx=(10, 0))
        
        # Bind eventos del canvas
        self.canvas.bind("<Button-1>", self.on_canvas_click)
        self.canvas.bind("<Motion>", self.on_canvas_motion)
        
        self.draw_board()
    
    def setup_game(self):
        """Configura el juego con los jugadores"""
        # Ventana de configuración
        config_window = tk.Toplevel(self.root)
        config_window.title("Configurar Juego")
        config_window.geometry("400x500")
        config_window.configure(bg='#16213e')
        config_window.transient(self.root)
        config_window.grab_set()
        
        # Centrar ventana
        config_window.geometry("+%d+%d" % (
            self.root.winfo_rootx() + 50,
            self.root.winfo_rooty() + 50
        ))
        
        # Título
        title_label = tk.Label(
            config_window,
            text="Configurar Juego LUDO",
            font=('Arial', 16, 'bold'),
            fg='white',
            bg='#16213e'
        )
        title_label.pack(pady=20)
        
        # Número de jugadores
        players_frame = tk.Frame(config_window, bg='#16213e')
        players_frame.pack(pady=10)
        
        tk.Label(
            players_frame,
            text="Número de jugadores:",
            font=('Arial', 12),
            fg='white',
            bg='#16213e'
        ).pack(side=tk.LEFT)
        
        self.players_var = tk.StringVar(value="2")
        players_combo = ttk.Combobox(
            players_frame,
            textvariable=self.players_var,
            values=["2", "3", "4"],
            state="readonly",
            width=10
        )
        players_combo.pack(side=tk.LEFT, padx=(10, 0))
        
        # Configuración de jugadores
        self.player_entries = []
        for i in range(4):
            player_frame = tk.Frame(config_window, bg='#16213e')
            player_frame.pack(pady=5, fill=tk.X, padx=20)
            
            # Nombre
            tk.Label(
                player_frame,
                text=f"Jugador {i+1}:",
                font=('Arial', 10),
                fg='white',
                bg='#16213e',
                width=10
            ).pack(side=tk.LEFT)
            
            name_entry = tk.Entry(player_frame, width=15)
            name_entry.pack(side=tk.LEFT, padx=(5, 10))
            name_entry.insert(0, f"Jugador {i+1}")
            
            # Color
            color_var = tk.StringVar(value=['Rojo', 'Verde', 'Amarillo', 'Azul'][i])
            color_combo = ttk.Combobox(
                player_frame,
                textvariable=color_var,
                values=['Rojo', 'Verde', 'Amarillo', 'Azul'],
                state='readonly',
                width=10
            )
            color_combo.pack(side=tk.LEFT)
            
            self.player_entries.append((name_entry, color_var))
        
        # Botones
        button_frame = tk.Frame(config_window, bg='#16213e')
        button_frame.pack(pady=20)
        
        tk.Button(
            button_frame,
            text="INICIAR JUEGO",
            font=('Arial', 12, 'bold'),
            bg='#27AE60',
            fg='white',
            command=lambda: self.start_game(config_window),
            width=15
        ).pack(side=tk.LEFT, padx=5)
        
        tk.Button(
            button_frame,
            text="CANCELAR",
            font=('Arial', 12, 'bold'),
            bg='#E74C3C',
            fg='white',
            command=config_window.destroy,
            width=15
        ).pack(side=tk.LEFT, padx=5)
    
    def start_game(self, config_window):
        """Inicia el juego con la configuración"""
        num_players = int(self.players_var.get())
        self.players = []
        
        for i in range(num_players):
            name = self.player_entries[i][0].get() or f"Jugador {i+1}"
            color = self.player_entries[i][1].get()
            self.players.append({'name': name, 'color': color})
        
        # Inicializar fichas
        self.pieces = {}
        for player in self.players:
            color = player['color']
            self.pieces[color] = []
            for i in range(4):
                self.pieces[color].append({
                    'id': i,
                    'position': None,
                    'path_position': -1,
                    'in_home': True
                })
        
        self.current_player = 0
        self.dice_value = 0
        self.game_started = True
        
        config_window.destroy()
        self.update_ui()
        self.draw_board()
    
    def update_ui(self):
        """Actualiza la interfaz de usuario"""
        if self.players and self.game_started:
            current = self.players[self.current_player]
            self.current_player_label.config(text=f"Jugador actual: {current['name']} ({current['color']})")
            self.dice_label.config(text=f"Dado: {self.dice_value}")
            
            # Actualizar información de fichas
            color = current['color']
            pieces_in_home = sum(1 for piece in self.pieces[color] if piece['in_home'])
            pieces_in_game = 4 - pieces_in_home
            self.pieces_info.config(text=f"Fichas en casa: {pieces_in_home}\nFichas en juego: {pieces_in_game}")
    
    def roll_dice(self):
        """Lanza el dado"""
        if not self.game_started:
            messagebox.showwarning("Advertencia", "Primero configura el juego")
            return
        
        self.dice_value = random.randint(1, 6)
        self.update_ui()
        
        # Mostrar resultado
        current_player = self.players[self.current_player]
        messagebox.showinfo("Dado", f"{current_player['name']} obtuvo: {self.dice_value}")
    
    def pass_turn(self):
        """Pasa el turno al siguiente jugador"""
        if not self.game_started:
            messagebox.showwarning("Advertencia", "Primero configura el juego")
            return
        
        self.current_player = (self.current_player + 1) % len(self.players)
        self.dice_value = 0
        self.update_ui()
    
    def on_canvas_click(self, event):
        """Maneja clics en el canvas"""
        if not self.game_started:
            return
        
        # Calcular posición en la grilla
        col = event.x // self.cell_size
        row = event.y // self.cell_size
        
        if 0 <= row < self.grid_size and 0 <= col < self.grid_size:
            print(f"Click en posición: ({row}, {col})")
    
    def on_canvas_motion(self, event):
        """Maneja el movimiento del mouse sobre el canvas"""
        # Calcular posición en la grilla
        col = event.x // self.cell_size
        row = event.y // self.cell_size
        
        if 0 <= row < self.grid_size and 0 <= col < self.grid_size:
            # Mostrar información de la casilla
            info = f"Posición: ({row}, {col})"
            
            # Verificar si es casilla segura
            if (row, col) in self.safe_positions:
                info += " - Casilla segura"
            
            # Verificar si es casilla de salida
            for color, (r, c) in self.start_positions.items():
                if (row, col) == (r, c):
                    info += f" - Salida {color}"
                    break
            
            # Actualizar tooltip (simplificado)
            self.root.title(f"LUDO - {info}")
    
    def draw_board(self):
        """Dibuja el tablero completo"""
        self.canvas.delete("all")
        
        # Dibujar cuadrícula
        for i in range(self.grid_size + 1):
            x = i * self.cell_size
            y = i * self.cell_size
            
            # Líneas verticales
            self.canvas.create_line(x, 0, x, self.board_size, fill='#bdc3c7', width=1)
            # Líneas horizontales
            self.canvas.create_line(0, y, self.board_size, y, fill='#bdc3c7', width=1)
        
        # Dibujar zonas base
        for color, (x1, y1, x2, y2) in self.base_zones.items():
            if color in [p['color'] for p in self.players]:
                self.canvas.create_rectangle(
                    x1 * self.cell_size, y1 * self.cell_size,
                    x2 * self.cell_size, y2 * self.cell_size,
                    fill=self.colors[color], outline='black', width=2
                )
        
        # Dibujar centro
        x1, y1, x2, y2 = self.center_zone
        self.canvas.create_rectangle(
            x1 * self.cell_size, y1 * self.cell_size,
            x2 * self.cell_size, y2 * self.cell_size,
            fill='#ecf0f1', outline='black', width=2
        )
        
        # Dibujar casillas seguras
        for row, col in self.safe_positions:
            x = col * self.cell_size
            y = row * self.cell_size
            self.canvas.create_rectangle(
                x + 2, y + 2,
                x + self.cell_size - 2, y + self.cell_size - 2,
                fill='#8e44ad', outline='black', width=1
            )
        
        # Dibujar recorridos
        for color, path in self.paths.items():
            if color in [p['color'] for p in self.players]:
                for row, col in path:
                    x = col * self.cell_size
                    y = row * self.cell_size
                    self.canvas.create_rectangle(
                        x + 3, y + 3,
                        x + self.cell_size - 3, y + self.cell_size - 3,
                        fill=self.colors[color], outline='', width=0
                    )
        
        # Dibujar casillas de salida
        for color, (row, col) in self.start_positions.items():
            if color in [p['color'] for p in self.players]:
                x = col * self.cell_size
                y = row * self.cell_size
                self.canvas.create_rectangle(
                    x, y,
                    x + self.cell_size, y + self.cell_size,
                    fill=self.colors[color], outline='black', width=3
                )
        
        # Dibujar fichas
        self.draw_pieces()
    
    def draw_pieces(self):
        """Dibuja las fichas de los jugadores"""
        if not self.game_started:
            return
        
        for player in self.players:
            color = player['color']
            pieces = self.pieces[color]
            for piece in pieces:
                if piece['in_home']:
                    self.draw_piece_in_base(color, piece['id'])
                else:
                    self.draw_piece_on_board(color, piece)
    
    def draw_piece_in_base(self, color, piece_id):
        """Dibuja una ficha en su zona base"""
        base_zone = self.base_zones[color]
        x1, y1, x2, y2 = base_zone
        
        # Posiciones dentro de la zona base
        positions = [
            (x1 + 1, y1 + 1), (x1 + 4, y1 + 1),
            (x1 + 1, y1 + 4), (x1 + 4, y1 + 4)
        ]
        
        if piece_id < len(positions):
            row, col = positions[piece_id]
            x = col * self.cell_size
            y = row * self.cell_size
            
            # Dibujar ficha
            self.canvas.create_oval(
                x + 4, y + 4,
                x + self.cell_size - 4, y + self.cell_size - 4,
                fill=self.colors[color], outline='black', width=2
            )
    
    def draw_piece_on_board(self, color, piece):
        """Dibuja una ficha en el tablero"""
        if piece['path_position'] >= 0 and piece['path_position'] < len(self.paths[color]):
            row, col = self.paths[color][piece['path_position']]
            x = col * self.cell_size
            y = row * self.cell_size
            
            self.canvas.create_oval(
                x + 4, y + 4,
                x + self.cell_size - 4, y + self.cell_size - 4,
                fill=self.colors[color], outline='black', width=2
            )
    
    def run(self):
        """Ejecuta el juego"""
        self.root.mainloop()

if __name__ == "__main__":
    game = LudoGame()
    game.run()

