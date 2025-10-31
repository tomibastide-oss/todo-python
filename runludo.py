#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Ludo – Tablero por Grilla (15x15) con colores y recorrido exacto
Autor: ChatGPT (prompt engineer → Martin Martinez)
"""

from __future__ import annotations
import argparse
import sys
import tkinter as tk
from tkinter import filedialog, messagebox, ttk

# ---------- Parámetros ----------
DEFAULT_CELL = 36  # tamaño de celda (px)
GRID_SIZE = 15     # 15x15 celdas

# Paleta
COLORS = {
    "RED": "#E74C3C",
    "GREEN": "#27AE60",
    "YELLOW": "#F1C40F",
    "BLUE": "#2980B9",
    "WHITE": "#FFFFFF",
    "GRID": "#DADFE1",  # más suave para simular cuadrícula invisible
    "CENTER": "#ECF0F1",
    "SAFE": "#8E44AD",
    "TEXT": "#2C3E50",
}

# Coordenadas clave (fila, col)
BASES = {
    "RED":    (range(0, 6),  range(0, 6)),    # sup-izq
    "GREEN":  (range(0, 6),  range(9, 15)),   # sup-der
    "BLUE":   (range(9, 15), range(0, 6)),    # inf-izq
    "YELLOW": (range(9, 15), range(9, 15)),   # inf-der
}

CENTER_BLOCK = (range(6, 9), range(6, 9))  # 3x3

# Tramos finales hacia el centro
HOME_STRETCH = {
    "RED":    [(r, 7) for r in range(1, 6)],     # arriba → abajo
    "GREEN":  [(7, c) for c in range(9, 14)],    # derecha → centro
    "YELLOW": [(r, 7) for r in range(9, 14)],    # abajo → arriba
    "BLUE":   [(7, c) for c in range(1, 6)],     # izquierda → centro
}

# Casillas de salida
START_CELLS = {
    "RED":    (6, 1),
    "GREEN":  (1, 8),
    "YELLOW": (8, 13),
    "BLUE":   (13, 6),
}

# Casillas seguras
SAFE_CELLS = [
    (6, 4), (3, 8), (8, 10), (12, 8),
    (8, 2), (2, 6), (6, 12), (10, 6),
]

# ---------- Recorridos exactos ----------
PATHS = {
    "RED": [
        (6,1),(6,2),(6,3),(6,4),(6,5),(5,6),(4,6),(3,6),(2,6),(1,6),(0,6),(0,7),(0,8),
        (1,8),(2,8),(3,8),(4,8),(5,8),(6,9),(6,10),(6,11),(6,12),(6,13),(6,14),(7,14),
        (8,14),(8,13),(8,12),(8,11),(8,10),(8,9),(9,8),(10,8),(11,8),(12,8),(13,8),
        (14,8),(14,7),(14,6),(13,6),(12,6),(11,6),(10,6),(9,6),(8,5),(8,4),(8,3),
        (8,2),(8,1),(8,0),(7,0),(7,1),(7,2),(7,3),(7,4),(7,5),(7,6)
    ],
    "GREEN": [
        (1,8),(2,8),(3,8),(4,8),(5,8),(6,9),(6,10),(6,11),(6,12),(6,13),(6,14),(7,14),
        (8,14),(8,13),(8,12),(8,11),(8,10),(8,9),(9,8),(10,8),(11,8),(12,8),(13,8),
        (14,8),(14,7),(14,6),(13,6),(12,6),(11,6),(10,6),(9,6),(8,5),(8,4),(8,3),
        (8,2),(8,1),(8,0),(7,0),(6,0),(6,1),(6,2),(6,3),(6,4),(6,5),(5,6),(4,6),
        (3,6),(2,6),(1,6),(0,6),(0,7),(1,7),(2,7),(3,7),(4,7),(5,7),(6,7)
    ],
    "YELLOW": [
        (8,13),(8,12),(8,11),(8,10),(8,9),(9,8),(10,8),(11,8),(12,8),(13,8),(14,8),
        (14,7),(14,6),(13,6),(12,6),(11,6),(10,6),(9,6),(8,5),(8,4),(8,3),(8,2),
        (8,1),(8,0),(7,0),(6,0),(6,1),(6,2),(6,3),(6,4),(6,5),(5,6),(4,6),(3,6),
        (2,6),(1,6),(0,6),(0,7),(0,8),(1,8),(2,8),(3,8),(4,8),(5,8),(6,9),(6,10),
        (6,11),(6,12),(6,13),(6,14),(7,14),(7,13),(7,12),(7,11),(7,10),(7,9),(7,8)
    ],
    "BLUE": [
        (13,6),(12,6),(11,6),(10,6),(9,6),(8,5),(8,4),(8,3),(8,2),(8,1),(8,0),(7,0),
        (6,0),(6,1),(6,2),(6,3),(6,4),(6,5),(5,6),(4,6),(3,6),(2,6),(1,6),(0,6),
        (0,7),(0,8),(1,8),(2,8),(3,8),(4,8),(5,8),(6,9),(6,10),(6,11),(6,12),(6,13),
        (6,14),(7,14),(8,14),(8,13),(8,12),(8,11),(8,10),(8,9),(9,8),(10,8),(11,8),
        (12,8),(13,8),(14,8),(14,7),(13,7),(12,7),(11,7),(10,7),(9,7),(8,7)
    ],
}

# ---------- Prompt TRAE ----------
PROMPT_TRAE = """..."""  # (Aquí va todo el prompt detallado que te pasé antes)

# ---------- Clase principal ----------
class LudoBoardApp:
    def __init__(self, root: tk.Tk, cell_size: int = DEFAULT_CELL):
        self.root = root
        self.root.title("Ludo – Tablero por Grilla 15x15")
        self.cell = int(cell_size)
        self.size_px = self.cell * GRID_SIZE

        # Canvas
        self.canvas = tk.Canvas(root, width=self.size_px, height=self.size_px, bg=COLORS["WHITE"], highlightthickness=0)
        self.canvas.pack(side=tk.TOP, fill=tk.NONE, expand=False)

        bottom = ttk.Frame(root)
        bottom.pack(side=tk.TOP, fill=tk.X, padx=8, pady=6)

        self.cell_var = tk.IntVar(value=self.cell)
        ttk.Label(bottom, text="Tamaño de celda:").pack(side=tk.LEFT)
        ttk.Entry(bottom, width=5, textvariable=self.cell_var).pack(side=tk.LEFT, padx=(4, 10))
        ttk.Button(bottom, text="Redibujar", command=self.redraw_with_new_cell).pack(side=tk.LEFT)
        ttk.Button(bottom, text="Exportar imagen", command=self.export_image).pack(side=tk.LEFT, padx=(10,jugar_ludo.batel nu 0))
        ttk.Button(bottom, text="Exportar prompt TRAE", command=self.export_prompt_trae).pack(side=tk.LEFT, padx=(10, 0))

        self.status = ttk.Label(bottom, text="Listo", foreground=COLORS["TEXT"])
        self.status.pack(side=tk.RIGHT)

        # Tooltip
        self.tooltip = tk.Label(self.canvas, bg="#FFFFE0", fg="#000000", bd=1, relief="solid", padx=3, pady=1, font=("Arial", 9))
        self.tooltip.place_forget()
        self.canvas.bind("<Motion>", self._on_motion)
        self.canvas.bind("<Leave>", lambda e: self.tooltip.place_forget())

        self.draw_board()

    def _on_motion(self, event):
        """Muestra información sobre la casilla al pasar el mouse."""
        x, y = event.x, event.y
        row = y // self.cell
        col = x // self.cell
        if 0 <= row < GRID_SIZE and 0 <= col < GRID_SIZE:
            cell_info = []
            pos = (row, col)
            # Verificar diferentes tipos de casillas
            if any(pos in path for path in PATHS.values()):
                cell_info.append("Casilla de recorrido")
            if pos in SAFE_CELLS:
                cell_info.append("Casilla segura")
            if pos in START_CELLS.values():
                cell_info.append("Casilla de salida")
            if cell_info:
                info = f"({row}, {col}) - {', '.join(cell_info)}"
                self.tooltip.config(text=info)
                self.tooltip.place(x=x+10, y=y+10)
            else:
                self.tooltip.place_forget()
        else:
            self.tooltip.place_forget()

    def export_prompt_trae(self):
        """Guarda el prompt completo para TRAE en un archivo .txt"""
        file_path = filedialog.asksaveasfilename(
            title="Guardar prompt TRAE", defaultextension=".txt",
            filetypes=[("Archivo de texto", "*.txt")]
        )
        if not file_path:
            return
        with open(file_path, "w", encoding="utf-8") as f:
            f.write(PROMPT_TRAE)
        self.status.config(text=f"Prompt TRAE guardado en {file_path}")

    def redraw_with_new_cell(self):
        """Actualiza el tablero con el nuevo tamaño de celda especificado"""
        try:
            new_cell = int(self.cell_var.get())
            if not (12 <= new_cell <= 80):
                raise ValueError("El tamaño debe estar entre 12 y 80 píxeles")
            
            self.cell = new_cell
            self.size_px = self.cell * GRID_SIZE
            
            # Actualizar tamaño del canvas
            self.canvas.config(width=self.size_px, height=self.size_px)
            
            # Redibujar el tablero
            self.canvas.delete("all")  # Limpiar el canvas
            self.draw_board()
            
            self.status.config(text="Tablero redibujado")
            
        except ValueError as e:
            messagebox.showerror("Error", str(e))
            self.cell_var.set(self.cell)  # Restaurar valor anterior
            self.status.config(text="Error al redibujar")

    def export_image(self):
        """Exporta el tablero como imagen PNG"""
        file_path = filedialog.asksaveasfilename(
            title="Guardar imagen", defaultextension=".png",
            filetypes=[("Imagen PNG", "*.png")]
        )
        if not file_path:
            return
        try:
            self.canvas.postscript(file=file_path.replace('.png', '.eps'))
            self.status.config(text=f"Imagen guardada en {file_path}")
        except Exception as e:
            messagebox.showerror("Error", f"No se pudo guardar la imagen: {e}")
            self.status.config(text="Error al guardar imagen")

    def draw_board(self):
        """Dibuja el tablero completo de Ludo"""
        # Limpiar canvas
        self.canvas.delete("all")
        
        # Dibujar cuadrícula de fondo
        for i in range(GRID_SIZE + 1):
            # Líneas verticales
            x = i * self.cell
            self.canvas.create_line(x, 0, x, self.size_px, fill=COLORS["GRID"], width=1)
            # Líneas horizontales
            y = i * self.cell
            self.canvas.create_line(0, y, self.size_px, y, fill=COLORS["GRID"], width=1)
        
        # Dibujar bases de colores
        for color, (rows, cols) in BASES.items():
            for row in rows:
                for col in cols:
                    x1, y1 = col * self.cell, row * self.cell
                    x2, y2 = x1 + self.cell, y1 + self.cell
                    self.canvas.create_rectangle(x1, y1, x2, y2, fill=COLORS[color], outline="")
        
        # Dibujar bloque central
        for row in CENTER_BLOCK[0]:
            for col in CENTER_BLOCK[1]:
                x1, y1 = col * self.cell, row * self.cell
                x2, y2 = x1 + self.cell, y1 + self.cell
                self.canvas.create_rectangle(x1, y1, x2, y2, fill=COLORS["CENTER"], outline="")
        
        # Dibujar casillas de salida
        for color, (row, col) in START_CELLS.items():
            x1, y1 = col * self.cell, row * self.cell
            x2, y2 = x1 + self.cell, y1 + self.cell
            self.canvas.create_rectangle(x1, y1, x2, y2, fill=COLORS[color], outline="black", width=2)
        
        # Dibujar casillas seguras
        for row, col in SAFE_CELLS:
            x1, y1 = col * self.cell, row * self.cell
            x2, y2 = x1 + self.cell, y1 + self.cell
            self.canvas.create_rectangle(x1, y1, x2, y2, fill=COLORS["SAFE"], outline="black", width=2)
        
        # Dibujar recorridos
        for color, path in PATHS.items():
            for i, (row, col) in enumerate(path):
                x1, y1 = col * self.cell, row * self.cell
                x2, y2 = x1 + self.cell, y1 + self.cell
                # Hacer el recorrido más visible
                self.canvas.create_rectangle(x1+2, y1+2, x2-2, y2-2, fill=COLORS[color], outline="")
        
        # Dibujar tramos finales hacia el centro
        for color, stretch in HOME_STRETCH.items():
            for row, col in stretch:
                x1, y1 = col * self.cell, row * self.cell
                x2, y2 = x1 + self.cell, y1 + self.cell
                self.canvas.create_rectangle(x1, y1, x2, y2, fill=COLORS[color], outline="black", width=2)

def parse_args(argv=None):
    p = argparse.ArgumentParser(description="Ludo – Tablero por Grilla 15x15 (Tkinter)")
    p.add_argument("--cell", type=int, default=DEFAULT_CELL, help="Tamaño de celda (12–80)")
    return p.parse_args(argv)
1
def main(argv=None):
    args = parse_args(argv)
    root = tk.Tk()
    app = LudoBoardApp(root, cell_size=args.cell)
    root.mainloop()

if __name__ == "__main__":
    sys.exit(main())
    