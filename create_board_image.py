#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Creador de imagen de fondo para el tablero de Ludo
Genera una imagen PNG del tablero clásico de Ludo
"""

from PIL import Image, ImageDraw, ImageFont
import os

def create_ludo_board_image():
    """Crea una imagen del tablero de Ludo"""
    # Configuración
    board_size = 600  # Tamaño de la imagen
    cell_size = board_size // 15  # 15x15 grid
    margin = 20
    
    # Crear imagen
    img = Image.new('RGB', (board_size + 2*margin, board_size + 2*margin), 'white')
    draw = ImageDraw.Draw(img)
    
    # Colores
    colors = {
        'red': '#E74C3C',
        'green': '#27AE60', 
        'yellow': '#F1C40F',
        'blue': '#2980B9',
        'white': '#FFFFFF',
        'gray': '#BDC3C7',
        'purple': '#8E44AD'
    }
    
    # Dibujar cuadrícula
    for i in range(16):
        x = margin + i * cell_size
        y = margin + i * cell_size
        
        # Líneas verticales
        draw.line([x, margin, x, margin + board_size], fill=colors['gray'], width=1)
        # Líneas horizontales
        draw.line([margin, y, margin + board_size, y], fill=colors['gray'], width=1)
    
    # Dibujar zonas base (esquinas)
    base_zones = {
        'green': (0, 0, 6, 6),      # Superior izquierda
        'yellow': (0, 9, 6, 15),    # Superior derecha
        'red': (9, 9, 15, 15),      # Inferior derecha
        'blue': (9, 0, 15, 6)      # Inferior izquierda
    }
    
    for color_name, (x1, y1, x2, y2) in base_zones.items():
        x = margin + x1 * cell_size
        y = margin + y1 * cell_size
        width = (x2 - x1) * cell_size
        height = (y2 - y1) * cell_size
        
        draw.rectangle([x, y, x + width, y + height], fill=colors[color_name], outline='black', width=2)
        
        # Dibujar fichas en la zona base
        piece_positions = [
            (x1 + 1, y1 + 1), (x1 + 4, y1 + 1),
            (x1 + 1, y1 + 4), (x1 + 4, y1 + 4)
        ]
        
        for px, py in piece_positions:
            px_pos = margin + px * cell_size + cell_size//4
            py_pos = margin + py * cell_size + cell_size//4
            draw.ellipse([px_pos, py_pos, px_pos + cell_size//2, py_pos + cell_size//2], 
                        fill=colors[color_name], outline='black', width=2)
    
    # Dibujar centro
    center_x = margin + 6 * cell_size
    center_y = margin + 6 * cell_size
    center_size = 3 * cell_size
    
    draw.rectangle([center_x, center_y, center_x + center_size, center_y + center_size], 
                  fill=colors['white'], outline='black', width=3)
    
    # Dibujar casillas seguras (con estrellas)
    safe_positions = [
        (1, 6), (6, 13), (13, 8), (8, 1)
    ]
    
    for row, col in safe_positions:
        x = margin + col * cell_size
        y = margin + row * cell_size
        
        # Dibujar casilla segura
        draw.rectangle([x + 4, y + 4, x + cell_size - 4, y + cell_size - 4], 
                      fill=colors['purple'], outline='black', width=2)
        
        # Dibujar estrella
        star_size = cell_size // 3
        star_x = x + cell_size // 2
        star_y = y + cell_size // 2
        
        # Estrella simple (dibujada como un círculo con texto)
        draw.ellipse([star_x - star_size//2, star_y - star_size//2, 
                     star_x + star_size//2, star_y + star_size//2], 
                    fill='white', outline='black', width=1)
    
    # Dibujar recorridos de colores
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
        for row, col in path:
            x = margin + col * cell_size
            y = margin + row * cell_size
            draw.rectangle([x + 2, y + 2, x + cell_size - 2, y + cell_size - 2], 
                          fill=colors[color_name], outline='', width=0)
    
    # Guardar imagen
    img.save('fondo_ludo_tablero.png')
    print("Imagen del tablero creada: fondo_ludo_tablero.png")
    return img

if __name__ == '__main__':
    create_ludo_board_image()
