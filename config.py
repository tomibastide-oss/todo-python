#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Configuración del juego Ludo
"""

# Configuración de la ventana
WINDOW_CONFIG = {
    'width': 1000,
    'height': 700,
    'title': 'LUDO - Juego de Mesa',
    'resizable': True,
    'fullscreen': False
}

# Configuración del tablero
BOARD_CONFIG = {
    'grid_size': 15,
    'cell_size': 0,  # Se calcula automáticamente
    'border_width': 2,
    'grid_color': (0.8, 0.8, 0.8, 1),
    'background_color': (0.95, 0.95, 0.95, 1)
}

# Colores de los jugadores
PLAYER_COLORS = {
    'Rojo': {
        'primary': (0.9, 0.2, 0.2, 1),
        'secondary': (0.7, 0.1, 0.1, 1),
        'light': (0.95, 0.6, 0.6, 1)
    },
    'Verde': {
        'primary': (0.2, 0.8, 0.2, 1),
        'secondary': (0.1, 0.6, 0.1, 1),
        'light': (0.6, 0.95, 0.6, 1)
    },
    'Amarillo': {
        'primary': (0.9, 0.9, 0.2, 1),
        'secondary': (0.7, 0.7, 0.1, 1),
        'light': (0.95, 0.95, 0.6, 1)
    },
    'Azul': {
        'primary': (0.2, 0.2, 0.9, 1),
        'secondary': (0.1, 0.1, 0.7, 1),
        'light': (0.6, 0.6, 0.95, 1)
    }
}

# Configuración de las zonas base
BASE_ZONES = {
    'Rojo': (0, 0, 6, 6),      # Esquina superior izquierda
    'Verde': (0, 9, 6, 15),    # Esquina superior derecha
    'Amarillo': (9, 9, 15, 15), # Esquina inferior derecha
    'Azul': (9, 0, 15, 6)      # Esquina inferior izquierda
}

# Centro del tablero
CENTER_ZONE = (6, 6, 9, 9)

# Casillas de salida para cada color
START_POSITIONS = {
    'Rojo': (6, 1),
    'Verde': (1, 8),
    'Amarillo': (8, 13),
    'Azul': (13, 6)
}

# Casillas seguras (protegidas)
SAFE_POSITIONS = [
    (6, 4), (3, 8), (8, 10), (12, 8),
    (8, 2), (2, 6), (6, 12), (10, 6)
]

# Recorridos para cada color (coordenadas del tablero)
PATHS = {
    'Rojo': [
        (6,1),(6,2),(6,3),(6,4),(6,5),(5,6),(4,6),(3,6),(2,6),(1,6),(0,6),(0,7),(0,8),
        (1,8),(2,8),(3,8),(4,8),(5,8),(6,9),(6,10),(6,11),(6,12),(6,13),(6,14),(7,14),
        (8,14),(8,13),(8,12),(8,11),(8,10),(8,9),(9,8),(10,8),(11,8),(12,8),(13,8),
        (14,8),(14,7),(14,6),(13,6),(12,6),(11,6),(10,6),(9,6),(8,5),(8,4),(8,3),
        (8,2),(8,1),(8,0),(7,0),(7,1),(7,2),(7,3),(7,4),(7,5),(7,6)
    ],
    'Verde': [
        (1,8),(2,8),(3,8),(4,8),(5,8),(6,9),(6,10),(6,11),(6,12),(6,13),(6,14),(7,14),
        (8,14),(8,13),(8,12),(8,11),(8,10),(8,9),(9,8),(10,8),(11,8),(12,8),(13,8),
        (14,8),(14,7),(14,6),(13,6),(12,6),(11,6),(10,6),(9,6),(8,5),(8,4),(8,3),
        (8,2),(8,1),(8,0),(7,0),(6,0),(6,1),(6,2),(6,3),(6,4),(6,5),(5,6),(4,6),
        (3,6),(2,6),(1,6),(0,6),(0,7),(1,7),(2,7),(3,7),(4,7),(5,7),(6,7)
    ],
    'Amarillo': [
        (8,13),(8,12),(8,11),(8,10),(8,9),(9,8),(10,8),(11,8),(12,8),(13,8),(14,8),
        (14,7),(14,6),(13,6),(12,6),(11,6),(10,6),(9,6),(8,5),(8,4),(8,3),(8,2),
        (8,1),(8,0),(7,0),(6,0),(6,1),(6,2),(6,3),(6,4),(6,5),(5,6),(4,6),(3,6),
        (2,6),(1,6),(0,6),(0,7),(0,8),(1,8),(2,8),(3,8),(4,8),(5,8),(6,9),(6,10),
        (6,11),(6,12),(6,13),(6,14),(7,14),(7,13),(7,12),(7,11),(7,10),(7,9),(7,8)
    ],
    'Azul': [
        (13,6),(12,6),(11,6),(10,6),(9,6),(8,5),(8,4),(8,3),(8,2),(8,1),(8,0),(7,0),
        (6,0),(6,1),(6,2),(6,3),(6,4),(6,5),(5,6),(4,6),(3,6),(2,6),(1,6),(0,6),
        (0,7),(0,8),(1,8),(2,8),(3,8),(4,8),(5,8),(6,9),(6,10),(6,11),(6,12),(6,13),
        (6,14),(7,14),(8,14),(8,13),(8,12),(8,11),(8,10),(8,9),(9,8),(10,8),(11,8),
        (12,8),(13,8),(14,8),(14,7),(13,7),(12,7),(11,7),(10,7),(9,7),(8,7)
    ]
}

# Configuración de la interfaz
UI_CONFIG = {
    'font_sizes': {
        'title': 48,
        'subtitle': 24,
        'button': 16,
        'label': 14,
        'small': 12
    },
    'colors': {
        'background': (0.1, 0.1, 0.2, 1),
        'text': (1, 1, 1, 1),
        'button_primary': (0.2, 0.8, 0.2, 1),
        'button_secondary': (0.8, 0.2, 0.2, 1),
        'button_disabled': (0.6, 0.6, 0.6, 1)
    },
    'spacing': {
        'small': 5,
        'medium': 10,
        'large': 20
    }
}

# Configuración del juego
GAME_CONFIG = {
    'pieces_per_player': 4,
    'dice_sides': 6,
    'win_condition': 'all_pieces_home',
    'safe_zone_size': 3,
    'max_players': 4,
    'min_players': 2
}

# Configuración de animaciones
ANIMATION_CONFIG = {
    'piece_move_duration': 0.5,
    'dice_roll_duration': 1.0,
    'fade_duration': 0.3,
    'scale_duration': 0.2
}
