import os
import tkinter as tk
from tkinter import ttk, messagebox, filedialog
import yt_dlp
import threading

# ================= CONFIGURACIÓN =================
DOWNLOAD_FOLDER = os.path.expanduser("~/Music")
AUDIO_QUALITY = "320"
AUDIO_FORMAT = "mp3"


def progress_hook(data):
    if data["status"] == "downloading":
        percent_str = data.get("_percent_str", "0%").strip().replace("%", "")
        try:
            percent = float(percent_str)
        except:
            percent = 0

        progress_var.set(percent)
        percent_label.config(text=f"{percent:.1f}%")
        status_label.config(text="Descargando...")
        root.update_idletasks()

    elif data["status"] == "finished":
        progress_var.set(100)
        percent_label.config(text="100%")
        status_label.config(text="Convirtiendo y limpiando audio...")
        root.update_idletasks()


def show_temp_error(message, seconds=4):
    """Muestra una ventana de error que se cierra sola"""
    error_win = tk.Toplevel(root)
    error_win.title("Error")
    error_win.geometry("380x120")
    error_win.resizable(False, False)
    error_win.attributes("-topmost", True)

    error_win.update_idletasks()
    x = (error_win.winfo_screenwidth() // 2) - 190
    y = (error_win.winfo_screenheight() // 2) - 60
    error_win.geometry(f"+{x}+{y}")

    tk.Label(error_win, text="❌ Error", font=("Arial", 12, "bold"), fg="red").pack(pady=(15, 5))
    tk.Label(error_win, text=message, wraplength=340, font=("Arial", 9)).pack(pady=5)

    def close():
        error_win.destroy()

    error_win.after(seconds * 1000, close)


def download_audio():
    url = url_entry.get().strip()

    if not url:
        show_temp_error("Pega una URL de YouTube")
        return

    def run_download():
        try:
            os.makedirs(DOWNLOAD_FOLDER, exist_ok=True)

            options = {
                # Preferimos formatos más limpios (m4a/aac primero)
                "format": "bestaudio[ext=m4a]/bestaudio[acodec^=mp4a]/bestaudio/best",

                "outtmpl": os.path.join(DOWNLOAD_FOLDER, "%(title)s.%(ext)s"),

                "postprocessors": [
                    {
                        "key": "FFmpegExtractAudio",
                        "preferredcodec": AUDIO_FORMAT,
                        "preferredquality": AUDIO_QUALITY,
                    }
                ],

                # ESTO ES LO NUEVO → elimina el silencio del final e inicio
                "postprocessor_args": {
                    "ffmpeg": [
                        "-af",
                        # Quita silencio del inicio y del final
                        "silenceremove=start_periods=1:start_duration=0.1:start_threshold=-50dB,"
                        "areverse,"
                        "silenceremove=start_periods=1:start_duration=0.1:start_threshold=-50dB,"
                        "areverse"
                    ]
                },

                "noplaylist": True,
                "progress_hooks": [progress_hook],
                "retries": 5,
                "quiet": True,
                "no_warnings": True,
            }

            # Reiniciar progreso
            progress_var.set(0)
            percent_label.config(text="0%")
            status_label.config(text="Iniciando descarga...")
            download_btn.config(state="disabled")
            root.update_idletasks()

            with yt_dlp.YoutubeDL(options) as ydl:
                ydl.download([url])

            # Éxito
            status_label.config(text="¡Descarga completada!")
            percent_label.config(text="100%")
            progress_var.set(100)

            # Limpiar el input automáticamente
            url_entry.delete(0, tk.END)

            messagebox.showinfo("Éxito", f"Archivo guardado en:\n{DOWNLOAD_FOLDER}")

        except Exception as e:
            status_label.config(text="Error en la descarga")
            progress_var.set(0)
            percent_label.config(text="0%")
            show_temp_error(str(e), seconds=5)

        finally:
            download_btn.config(state="normal")

    # Ejecutar en hilo separado para que la interfaz no se congele
    threading.Thread(target=run_download, daemon=True).start()


def choose_folder():
    global DOWNLOAD_FOLDER
    folder = filedialog.askdirectory(initialdir=DOWNLOAD_FOLDER)
    if folder:
        DOWNLOAD_FOLDER = folder
        folder_label.config(text=f"Carpeta: {DOWNLOAD_FOLDER}")


# ===================== VENTANA =====================
root = tk.Tk()
root.title("YouTube → MP3")
root.geometry("500x280")
root.resizable(False, False)

# URL
tk.Label(root, text="URL de YouTube:", font=("Arial", 11)).pack(pady=(15, 5))
url_entry = tk.Entry(root, width=55, font=("Arial", 10))
url_entry.pack(padx=20)
url_entry.focus()

# --- ATAJO: Enter para descargar ---
url_entry.bind("<Return>", lambda event: download_audio())

# Carpeta
folder_label = tk.Label(root, text=f"Carpeta: {DOWNLOAD_FOLDER}", font=("Arial", 9), fg="gray")
folder_label.pack(pady=(8, 0))
tk.Button(root, text="Cambiar carpeta", command=choose_folder).pack(pady=4)

# ====== BARRA DE PROGRESO CON PORCENTAJE ======
progress_frame = tk.Frame(root)
progress_frame.pack(pady=12)

progress_var = tk.DoubleVar()

progress_bar = ttk.Progressbar(
    progress_frame,
    variable=progress_var,
    maximum=100,
    length=380,
    mode="determinate"
)
progress_bar.pack()

# Porcentaje en el centro de la barra
percent_label = tk.Label(
    progress_frame,
    text="0%",
    font=("Arial", 9, "bold"),
    bg="#e0e0e0"
)
percent_label.place(relx=0.5, rely=0.5, anchor="center")

# Estado
status_label = tk.Label(root, text="", font=("Arial", 9), fg="#1565C0")
status_label.pack(pady=4)

# Botón de descarga
download_btn = tk.Button(
    root,
    text="Descargar MP3",
    command=download_audio,
    bg="#4CAF50",
    fg="white",
    font=("Arial", 12, "bold"),
    width=18,
    height=1
)
download_btn.pack(pady=8)

root.mainloop()