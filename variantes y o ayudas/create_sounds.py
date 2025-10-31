from gtts import gTTS
import os

# Textos para cada sonido
sounds = {
    'dice_roll': 'Rolling dice',
    'move_piece': 'Moving piece',
    'capture': 'Capture!',
    'win': 'Congratulations! You win!',
    'start_game': 'Game starting',
    'invalid_move': 'Invalid move'
}

# Música de fondo para cada tema (repetiremos el texto para hacerlo más largo)
background_texts = {
    'classic': 'Classic theme background music. ' * 3,
    'wood': 'Wood theme background music. ' * 3,
    'neon': 'Neon theme background music. ' * 3,
    'minimal': 'Minimal theme background music. ' * 3
}

def create_sound(text, filename, lang='en'):
    """Crear un archivo de sonido a partir de texto"""
    tts = gTTS(text=text, lang=lang, slow=False)
    tts.save(filename)
    print(f"Created {filename}")

def main():
    # Crear sonidos del juego
    for sound_name, text in sounds.items():
        create_sound(text, f"{sound_name}.mp3")
    
    # Crear música de fondo para cada tema
    for theme_name, text in background_texts.items():
        create_sound(text, f"background_{theme_name}.mp3")

if __name__ == "__main__":
    main()
    print("\nSonidos creados con éxito!")