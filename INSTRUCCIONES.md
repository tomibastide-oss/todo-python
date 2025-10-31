# 🎲 LUDO - Instrucciones de Uso

## 🚀 Cómo ejecutar el juego

### Opción 1: Versión con Tkinter (Recomendada)
```bash
python ludo_tkinter.py
```
**Ventajas:**
- ✅ No requiere instalación de dependencias adicionales
- ✅ Funciona inmediatamente con Python estándar
- ✅ Interfaz completa y funcional

### Opción 2: Versión con Kivy (Avanzada)
```bash
# Primero instalar Kivy (puede ser complicado en Windows)
pip install kivy kivymd

# Luego ejecutar
python main.py
```

## 🎮 Cómo jugar

### 1. Configurar el juego
1. Al abrir el juego, haz clic en **"CONFIGURAR JUEGO"**
2. Selecciona el número de jugadores (2-4)
3. Ingresa los nombres de los jugadores
4. Asigna colores a cada jugador
5. Haz clic en **"INICIAR JUEGO"**

### 2. Jugar
1. **LANZAR DADO**: Haz clic en el botón para obtener un número del 1-6
2. **MOVER FICHAS**: Haz clic en las fichas para moverlas (funcionalidad en desarrollo)
3. **PASAR TURNO**: Pasa el turno al siguiente jugador

## 🎯 Reglas del juego

### Objetivo
Llevar todas tus fichas desde tu zona base hasta el centro del tablero.

### Movimientos
- **Para sacar una ficha**: Necesitas un 6 en el dado
- **Movimiento normal**: Las fichas se mueven según el número del dado
- **Casillas seguras**: Las fichas están protegidas de ser capturadas
- **Captura**: Si aterrizas en una casilla con ficha del oponente, la capturas

### Zonas del tablero
- **Zonas base**: Esquinas coloreadas donde empiezan las fichas
- **Recorrido**: Camino de colores que siguen las fichas
- **Centro**: Zona final donde deben llegar todas las fichas
- **Casillas seguras**: Posiciones protegidas (marcadas en púrpura)

## 🎨 Colores y posiciones

### Colores de jugadores:
- **Rojo**: Esquina superior izquierda
- **Verde**: Esquina superior derecha
- **Amarillo**: Esquina inferior derecha
- **Azul**: Esquina inferior izquierda

### Casillas especiales:
- **Casillas de salida**: Punto de entrada al recorrido
- **Casillas seguras**: Protegen de ser capturadas
- **Centro**: Meta final del juego

## 🛠️ Controles

### Botones principales:
- **LANZAR DADO**: Obtiene un número aleatorio del 1-6
- **PASAR TURNO**: Cambia al siguiente jugador
- **CONFIGURAR JUEGO**: Abre el menú de configuración

### Interacción con el tablero:
- **Click en casillas**: Muestra información de la posición
- **Hover**: Información en tiempo real sobre la casilla
- **Fichas**: Haz clic para seleccionar y mover

## 🎯 Funcionalidades implementadas

### ✅ Completadas:
- [x] Menú de configuración de jugadores
- [x] Tablero 15x15 con diseño tradicional
- [x] Zonas base coloreadas para cada jugador
- [x] Centro del tablero en forma de estrella
- [x] Casillas seguras marcadas
- [x] Recorridos únicos para cada color
- [x] Sistema de dados funcional
- [x] Interfaz de usuario intuitiva
- [x] Fichas visuales para cada jugador

### 🚧 En desarrollo:
- [ ] Lógica de movimiento de fichas
- [ ] Sistema de captura de fichas
- [ ] Animaciones de movimiento
- [ ] Sonidos y efectos
- [ ] Guardar/cargar partidas

## 🐛 Solución de problemas

### Error: "No module named 'kivy'"
**Solución**: Usa la versión con Tkinter:
```bash
python ludo_tkinter.py
```

### Error: "Python not found"
**Solución**: Instala Python desde [python.org](https://python.org)

### El juego no se abre
**Solución**: Verifica que Python esté instalado correctamente:
```bash
python --version
```

## 📁 Estructura de archivos

```
Proyecto/
├── ludo_tkinter.py      # Versión principal (Tkinter)
├── main.py              # Versión avanzada (Kivy)
├── config.py            # Configuración del juego
├── requirements.txt     # Dependencias
├── install.py           # Instalador automático
├── README.md           # Documentación principal
└── INSTRUCCIONES.md    # Este archivo
```

## 🎮 Próximas mejoras

- [ ] Animaciones suaves de movimiento
- [ ] Efectos de sonido
- [ ] Modo multijugador en red
- [ ] Diferentes temas visuales
- [ ] Estadísticas de partidas
- [ ] Inteligencia artificial para jugadores

## 📞 Soporte

Si tienes problemas o sugerencias:
1. Revisa este archivo de instrucciones
2. Verifica que Python esté instalado correctamente
3. Usa la versión con Tkinter si hay problemas con Kivy

---

¡Disfruta jugando LUDO! 🎲🎮
