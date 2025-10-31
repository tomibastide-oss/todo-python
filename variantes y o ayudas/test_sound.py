import winsound
import time

# Crear un archivo WAV simple con un tono para pruebas
duration = 1000  # milisegundos
freq = 440  # Hz - La4
winsound.Beep(freq, duration)

# Prueba de reproducción asincrónica
winsound.PlaySound('SystemExclamation', winsound.SND_ALIAS | winsound.SND_ASYNC)
time.sleep(1)  # esperar 1 segundo
print("Si escuchaste dos sonidos diferentes, el sistema de sonido funciona correctamente.")