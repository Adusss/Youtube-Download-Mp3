
import os
import sys
import json
import shutil
import subprocess
import threading
from pathlib import Path

import yt_dlp
import customtkinter as ctk

from gui import MP3GUI


# ==========================================
# PATHS AND CONFIGURATION
# ==========================================

BASE_DIR = Path(__file__).resolve().parent
CONFIG_FILE = BASE_DIR / "config.json"


def get_default_download_dir():
    """Zwraca domyślny folder Pobrane w Windows."""

    downloads = Path.home() / "Downloads"

    if downloads.is_dir():
        return downloads

    return Path.home()


def load_download_dir():
    """Wczytuje zapisaną lokalizację pobierania."""

    default_dir = get_default_download_dir()

    try:
        if CONFIG_FILE.exists():
            config = json.loads(
                CONFIG_FILE.read_text(encoding="utf-8")
            )

            saved_dir = config.get("download_dir")

            if saved_dir:
                path = Path(saved_dir)

                if path.is_dir():
                    return path

    except (OSError, json.JSONDecodeError, TypeError):
        pass

    return default_dir


DOWNLOAD_DIR = load_download_dir()
DOWNLOAD_DIR.mkdir(parents=True, exist_ok=True)


def set_download_dir(path):
    """Zmienia i zapisuje lokalizację pobierania."""

    global DOWNLOAD_DIR

    new_dir = Path(path).expanduser()

    new_dir.mkdir(parents=True, exist_ok=True)

    DOWNLOAD_DIR = new_dir

    CONFIG_FILE.write_text(
        json.dumps(
            {"download_dir": str(DOWNLOAD_DIR)},
            indent=4,
            ensure_ascii=False,
        ),
        encoding="utf-8",
    )


# ==========================================
# YOUTUBE DOWNLOAD
# ==========================================

def download_youtube(
    url,
    progress_callback=None,
    finished_callback=None,
    error_callback=None,
):
    """Pobiera audio z YouTube i konwertuje do MP3."""

    def run():
        url_clean = url.strip()

        if not (
            "youtube.com/" in url_clean
            or "youtu.be/" in url_clean
        ):
            if error_callback:
                error_callback("Wklej prawidłowy link do YouTube.")
            return

        try:
            download_dir = DOWNLOAD_DIR
            download_dir.mkdir(parents=True, exist_ok=True)

            def progress_hook(data):
                if data.get("status") == "downloading":
                    downloaded = data.get("downloaded_bytes", 0)

                    total = (
                        data.get("total_bytes")
                        or data.get("total_bytes_estimate")
                    )

                    if total and progress_callback:
                        percent = downloaded / total * 100
                        progress_callback(percent)

                elif data.get("status") == "finished":
                    if progress_callback:
                        progress_callback(100)

            options = {
                "format": "bestaudio/best",
                "outtmpl": str(
                    download_dir / "%(title).200B.%(ext)s"
                ),
                "noplaylist": True,
                "windowsfilenames": True,
                "quiet": True,
                "no_warnings": True,
                "progress_hooks": [progress_hook],
                "postprocessors": [
                    {
                        "key": "FFmpegExtractAudio",
                        "preferredcodec": "mp3",
                        "preferredquality": "320",
                    },
                    {
                        "key": "FFmpegMetadata",
                    },
                    {
                        "key": "EmbedThumbnail",
                    },
                ],
                "writethumbnail": True,
            }

            with yt_dlp.YoutubeDL(options) as downloader:
                info = downloader.extract_info(
                    url_clean,
                    download=True,
                )

            title = info.get("title", "Pobrany plik")

            if finished_callback:
                finished_callback(
                    f"Pobieranie zakończone: {title}",
                    str(download_dir),
                )

        except Exception as error:
            if error_callback:
                error_callback(str(error))

    threading.Thread(target=run, daemon=True).start()


# ==========================================
# SPOTIFY DOWNLOAD
# ==========================================

def download_spotify(
    url,
    log_callback=None,
    finished_callback=None,
    error_callback=None,
):
    """Pobiera utwory z Spotify przez spotDL."""

    def run():
        url_clean = url.strip()

        if "open.spotify.com/" not in url_clean:
            if error_callback:
                error_callback("Wklej prawidłowy link Spotify.")
            return

        def log(message):
            if log_callback and message:
                log_callback(str(message))

        try:
            download_dir = DOWNLOAD_DIR
            download_dir.mkdir(parents=True, exist_ok=True)

            log("Rozpoczynam pobieranie Spotify...")
            log(f"Link: {url_clean}")
            log(f"Lokalizacja: {download_dir}")
            log("Uruchamiam spotDL...")
            log("--------------------------------")

            # Wybór interpretera Pythona

            if getattr(sys, "frozen", False):

                python_launcher = shutil.which("py")
                python_path = shutil.which("python")

                if python_launcher:
                    python_command = [
                        python_launcher,
                        "-3",
                        "-u",
                        "-m",
                        "spotdl",
                    ]

                elif python_path:
                    python_command = [
                        python_path,
                        "-u",
                        "-m",
                        "spotdl",
                    ]

                else:
                    raise RuntimeError(
                        "Nie znaleziono Pythona na komputerze.\n"
                        "Spotify wymaga zainstalowanego Pythona "
                        "oraz spotDL."
                    )

            else:
                python_command = [
                    sys.executable,
                    "-u",
                    "-m",
                    "spotdl",
                ]

            command = python_command + [
                "download",
                url_clean,
                "--threads",
                "1",
                "--output",
                str(
                    download_dir
                    / "{artist} - {title}.{output-ext}"
                ),
            ]

            # Kodowanie UTF-8 dla Windows

            env = os.environ.copy()
            env["PYTHONIOENCODING"] = "utf-8"
            env["PYTHONUTF8"] = "1"
            env["PYTHONLEGACYWINDOWSSTDIO"] = "0"
            env["NO_COLOR"] = "1"

            log("Uruchamiam proces pobierania...")

            startupinfo = None
            creationflags = 0

            if sys.platform == "win32":
                startupinfo = subprocess.STARTUPINFO()
                startupinfo.dwFlags |= subprocess.STARTF_USESHOWWINDOW
                startupinfo.wShowWindow = subprocess.SW_HIDE
                creationflags = subprocess.CREATE_NO_WINDOW

            process = subprocess.Popen(
                command,
                stdout=subprocess.PIPE,
                stderr=subprocess.STDOUT,
                text=True,
                encoding="utf-8",
                errors="replace",
                bufsize=1,
                env=env,
                startupinfo=startupinfo,
                creationflags=creationflags,
            )

            output_lines = []
            downloaded_count = 0

            if process.stdout:
                for line in process.stdout:
                    line = line.strip()

                    if not line:
                        continue

                    output_lines.append(line)
                    log(line)

                    if 'Downloaded "' in line:
                        downloaded_count += 1

            return_code = process.wait()

            if return_code != 0:
                error_text = "\n".join(output_lines[-15:])

                raise RuntimeError(
                    error_text or (
                        f"spotDL zakończył działanie. "
                        f"Kod błędu: {return_code}"
                    )
                )

            log("--------------------------------")
            log("Pobieranie Spotify zakończone.")
            log(f"Liczba pobranych utworów: {downloaded_count}")
            log(f"Pliki zapisane w: {download_dir}")

            if finished_callback:
                finished_callback(
                    f"Pobieranie zakończone! Utwory: {downloaded_count}",
                    str(download_dir),
                )

        except FileNotFoundError:
            message = (
                "Nie znaleziono Pythona lub spotDL.\n"
                "Zainstaluj spotDL poleceniem:\n"
                "py -3 -m pip install spotdl"
            )

            log(f"BŁĄD: {message}")

            if error_callback:
                error_callback(message)

        except Exception as error:
            log(f"BŁĄD: {error}")

            if error_callback:
                error_callback(str(error))

    threading.Thread(target=run, daemon=True).start()


# ==========================================
# START APPLICATION
# ==========================================

if __name__ == "__main__":

    ctk.set_appearance_mode("dark")
    ctk.set_default_color_theme("dark-blue")

    root = ctk.CTk()

    app = MP3GUI(
        root=root,
        youtube_download_func=download_youtube,
        spotify_download_func=download_spotify,
        save_download_location_func=set_download_dir,
        initial_download_dir=str(DOWNLOAD_DIR),
    )

    root.mainloop()
