#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Script de instalación para el juego Ludo
"""

import subprocess
import sys
import os

def install_requirements():
    """Instala las dependencias necesarias"""
    print("Instalando dependencias para LUDO...")
    
    try:
        # Instalar Kivy
        print("Instalando Kivy...")
        subprocess.check_call([sys.executable, "-m", "pip", "install", "kivy>=2.1.0"])
        
        # Instalar KivyMD (opcional, para mejor UI)
        print("Instalando KivyMD...")
        subprocess.check_call([sys.executable, "-m", "pip", "install", "kivymd>=1.1.1"])
        
        print("Instalacion completada exitosamente!")
        print("Puedes ejecutar el juego con: python main.py")
        
    except subprocess.CalledProcessError as e:
        print(f"Error durante la instalacion: {e}")
        print("Intenta ejecutar manualmente: pip install kivy kivymd")
        return False
    
    return True

def check_python_version():
    """Verifica la versión de Python"""
    version = sys.version_info
    if version.major < 3 or (version.major == 3 and version.minor < 7):
        print("Se requiere Python 3.7 o superior")
        print(f"   Version actual: {version.major}.{version.minor}.{version.micro}")
        return False
    
    print(f"Python {version.major}.{version.minor}.{version.micro} - Compatible")
    return True

def main():
    """Función principal del instalador"""
    print("=" * 50)
    print("LUDO - Instalador del juego")
    print("=" * 50)
    
    # Verificar versión de Python
    if not check_python_version():
        return
    
    # Instalar dependencias
    if install_requirements():
        print("\nTodo listo! El juego esta preparado para ejecutarse.")
        print("Comandos utiles:")
        print("   python main.py          - Ejecutar el juego")
        print("   python -m pip list      - Ver paquetes instalados")
        print("   python -m pip show kivy  - Ver informacion de Kivy")
    else:
        print("\nHubo problemas durante la instalacion.")
        print("Revisa los mensajes de error arriba.")

if __name__ == "__main__":
    main()
