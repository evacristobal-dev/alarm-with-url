'''Este proyecto no es tu típico reloj despertador. Puedes ingresar URLs de YouTube en un archivo de texto y diseñar el programa para leer este archivo en la aplicación. Si configuras una alarma para un momento específico,
el reloj despertador elegirá un enlace aleatorio de YouTube del archivo de texto y lo reproducirá.'''

import tkinter as tk
from datetime import datetime  # obtiene la hora actual del sistema
import time    # permite pausar el programa (sleep)
import threading   # permite la multitarea (ejecuta la alarma en un segundo plano sin congelar la ventana)
import random
import webbrowser   # para abrir enlaces 
import re  # valida el formato de la hora

#----Archivo con las urls de youtube
url_file = "videos.txt"

#----Evitar que se inicien varias alarmas al mismo tiempo
alarm_running = False

#----Función para cargar las url
def load_urls():
    with open(url_file,"r",encoding="utf-8") as f:
        # devuelve una lista de líneas "limpias" sin espacios ni saltos de línea. Para luego poder usar random sobre esa lista
        return [line.strip() for line in f if line.strip()]    # ["https://youtu.be/...", "https://youtu.be/..."]
    
#----Validar el fromato de la hora
def validate_time(time_str):
    return re.match(r"^\d{2}:\d{2}:\d{2}$", time_str) # Exactamente 2 dígitos : 2 dígitos : 2 dígitos 

#----Función activar alarma    
def set_alarm():
    global alarm_running
    alarm = entry.get()

    if not validate_time(alarm):
        root.after(0, lambda: mode.config(text="Invalid time format"))
        alarm_running = False
        return

    urls = load_urls()
    if not urls:
        root.after(0, lambda: mode.config(text="The file has no URLs"))
        alarm_running = False
        return

    root.after(0, lambda: mode.config(text="Alarm set"))

    while alarm_running:
        current_time = datetime.now().strftime("%H:%M:%S")

        if current_time == alarm:
            url = random.choice(urls)
            root.after(0, lambda: mode.config(text="ALARM!"))
            webbrowser.open(url)
            alarm_running = False
            break

        time.sleep(1)

def start_alarm():
    global alarm_running
    if alarm_running:
        mode.config(text="Alarm already running")
        return

    alarm_running = True
    threading.Thread(target=set_alarm, daemon=True).start()

# -------- GUI --------

root = tk.Tk()
root.title("Alarm with Video")
root.geometry("300x180")

tk.Label(root, text="Alarm time (HH:MM:SS)").pack(pady=5)

entry = tk.Entry(root, justify="center")
entry.pack()

tk.Button(root, text="Set alarm", command=start_alarm).pack(pady=10)

mode = tk.Label(root, text="", fg="blue")
mode.pack()

root.mainloop()