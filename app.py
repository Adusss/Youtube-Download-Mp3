import tkinter as tk
from tkinter import messagebox
import yt_dlp
import os
from pathlib import Path
import customtkinter as ctk
import threading

from gui import MP3GUI

ctk.set_appearance_mode("Dark")
ctk.set_default_color_theme("blue")


def download(url, progress_callback=None):

    def run():
        url_clean = url.strip()

        if not url_clean:
            messagebox.showerror("Error", "Paste Link.")
            return

        download_folder = str(Path.home() / "Downloads")

        def hook(d):
            if d['status'] == 'downloading':
                total = d.get('total_bytes') or d.get('total_bytes_estimate')
                downloaded = d.get('downloaded_bytes')

                if total and downloaded and progress_callback:
                    percent = downloaded / total
                    percent = min(percent, 0.99)
                    progress_callback(percent)

            if d['status'] == 'finished' and progress_callback:
                progress_callback(1.0)

        ydl_opts = {
            "format": "bestaudio/best",
            "outtmpl": os.path.join(download_folder, "%(title)s.%(ext)s"),
            "noplaylist": True,
            "writethumbnail": True,
            "progress_hooks": [hook],

            "postprocessors": [
                {
                    "key": "FFmpegExtractAudio",
                    "preferredcodec": "mp3",
                    "preferredquality": "320",
                },
                {"key": "EmbedThumbnail"},
            ],

            "prefer_ffmpeg": True,
            "keepvideo": False,
        }

        try:
            with yt_dlp.YoutubeDL(ydl_opts) as ydl:
                ydl.download([url_clean])

            messagebox.showinfo("Ready", f"Saved in: {download_folder}")

        except Exception as e:
            messagebox.showerror("Error", str(e))

    threading.Thread(target=run, daemon=True).start()


root = tk.Tk()
root.configure(bg="#1e1e2e")

app = MP3GUI(root, download)

root.mainloop()