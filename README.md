# 🎲 LUDO - Juego completo en Python con Kivy

Un juego de Ludo completamente funcional desarrollado en Python usando el framework Kivy.

## 🚀 Características

### ✨ Funcionalidades principales:
- **Menú principal** con selección de 2-4 jugadores
- **Tablero 15x15** con diseño tradicional del Ludo
- **4 colores de fichas**: Rojo, Verde, Amarillo y Azul
- **Zonas base** en las esquinas para cada jugador
- **Centro en forma de estrella** (3x3)
- **Casillas seguras** marcadas visualmente
- **Recorridos únicos** para cada color
- **Sistema de dados** funcional
- **Interfaz intuitiva** con controles fáciles de usar

### 🎮 Cómo jugar:
1. Ejecuta `python main.py`
2. Selecciona el número de jugadores (2-4)
3. Ingresa los nombres de los jugadores
4. Asigna colores a cada jugador
5. ¡Comienza a jugar!

### 🎯 Reglas del juego:
- Cada jugador tiene 4 fichas del mismo color
- Para sacar una ficha de casa, necesitas un 6 en el dado
- Las fichas se mueven según el número del dado
- Las casillas seguras protegen de ser capturadas
- El objetivo es llevar todas las fichas al centro

## 📦 Instalación

### Requisitos:
- Python 3.7 o superior
- Kivy 2.1.0 o superior

### Instalación:
```bash
# Instalar dependencias
pip install -r requirements.txt

# Ejecutar el juego
python main.py
```

## 🎨 Características visuales

### Colores del juego:
- **Rojo**: Esquina superior izquierda
- **Verde**: Esquina superior derecha  
- **Amarillo**: Esquina inferior derecha
- **Azul**: Esquina inferior izquierda

### Elementos del tablero:
- **Cuadrícula 15x15** con líneas de referencia
- **Zonas base** coloreadas para cada jugador
- **Centro del tablero** en forma de estrella
- **Casillas seguras** marcadas en púrpura
- **Recorridos de colores** para cada jugador

## 🎲 Controles del juego

- **LANZAR DADO**: Lanza el dado para obtener un número del 1-6
- **PASAR TURNO**: Pasa el turno al siguiente jugador
- **MENÚ PRINCIPAL**: Regresa al menú de configuración

## 🛠️ Estructura del proyecto

```
Proyecto/
├── main.py              # Archivo principal del juego
├── requirements.txt     # Dependencias de Python
├── README.md           # Documentación del proyecto
└── assets/             # Recursos gráficos (opcional)
```

## 🎯 Próximas mejoras

- [ ] Animaciones de movimiento de fichas
- [ ] Sonidos y efectos de audio
- [ ] Guardar/cargar partidas
- [ ] Modo multijugador en red
- [ ] Diferentes temas visuales
- [ ] Estadísticas de juego

## 🐛 Reportar problemas

Si encuentras algún error o tienes sugerencias, por favor crea un issue en el repositorio.

## 📄 Licencia

Este proyecto está bajo la Licencia MIT. Ver el archivo LICENSE para más detalles.

---

¡Disfruta jugando Ludo! 🎲🎮
