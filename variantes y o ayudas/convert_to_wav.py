from pydub import AudioSegment
import os
import tkinter as tk
from tkinter import filedialog, messagebox


def convert_mp3_to_wav(folder_path):
    """Convierte todos los MP3 de una carpeta a WAV"""
    converted = 0

    for filename in os.listdir(folder_path):
        if filename.lower().endswith('.mp3'):
            mp3_path = os.path.join(folder_path, filename)
            wav_path = os.path.join(folder_path, filename.replace('.mp3', '.wav'))

            try:
                audio = AudioSegment.from_mp3(mp3_path)
                audio.export(wav_path, format='wav')
                print(f"✅ {filename} → {os.path.basename(wav_path)}")

                # Eliminar MP3 original
                os.remove(mp3_path)
                print(f"🗑️  Eliminado: {filename}")
                converted += 1

            except Exception as e:
                print(f"⚠️ Error con {filename}: {e}")

    if converted == 0:
        messagebox.showinfo("Conversión completada", "No se encontraron archivos .mp3 en la carpeta.")
    else:
        messagebox.showinfo("Conversión completada", f"Se convirtieron {converted} archivos.")


def main():
    import argparse

    parser = argparse.ArgumentParser(description="Convertir MP3 a WAV (usa pydub + ffmpeg)")
    parser.add_argument('folder', nargs='?', help='Carpeta con archivos .mp3 (si se omite se abrirá un diálogo)')
    parser.add_argument('--no-gui', action='store_true', help='No usar diálogo gráfico aunque no se pase carpeta')
    args = parser.parse_args()

    folder_selected = None

    if args.folder:
        folder_selected = args.folder
    else:
        if args.no_gui:
            print('No se proporcionó carpeta y --no-gui está activo. Abortando.')
            return
        root = tk.Tk()
        root.withdraw()  # Oculta la ventana principal
        folder_selected = filedialog.askdirectory(title="Selecciona la carpeta con tus archivos MP3")

    if not folder_selected:
        messagebox.showinfo("Cancelado", "No seleccionaste ninguna carpeta.")
        return

    convert_mp3_to_wav(folder_selected)


if __name__ == "__main__":
    main()