
import customtkinter as ctk
from datetime import datetime
from tkinter import messagebox, filedialog
from pathlib import Path


# ==========================================
# KOLORY
# ==========================================

BG = "#080D16"
PANEL = "#101827"
CARD = "#141F30"
CARD_HOVER = "#1C2A3E"
BORDER = "#26364B"

TEXT = "#F1F5F9"
MUTED = "#8998AD"

SPOTIFY_GREEN = "#1DB954"
SPOTIFY_HOVER = "#19A34A"

YOUTUBE_RED = "#FF4B55"
YOUTUBE_HOVER = "#E63E48"

ACCENT_BLUE = "#477BFF"


class MP3GUI:

    def __init__(
        self,
        root,
        youtube_download_func,
        spotify_download_func,
        save_download_location_func,
        initial_download_dir,
    ):
        self.root = root

        self.youtube_download_func = youtube_download_func
        self.spotify_download_func = spotify_download_func
        self.save_download_location_func = save_download_location_func

        self.download_dir = Path(initial_download_dir)

        self.root.title("MP3 Maker")
        self.root.geometry("900x760")
        self.root.minsize(700, 650)
        self.root.configure(fg_color=BG)

        self.root.grid_columnconfigure(0, weight=1)
        self.root.grid_rowconfigure(0, weight=1)

        self.create_main_interface()

    # ======================================
    # GŁÓWNY INTERFEJS
    # ======================================

    def create_main_interface(self):

        self.main = ctk.CTkFrame(
            self.root,
            fg_color=BG,
            corner_radius=0,
        )
        self.main.grid(
            row=0,
            column=0,
            sticky="nsew",
            padx=25,
            pady=22,
        )

        self.main.grid_columnconfigure(0, weight=1)
        self.main.grid_rowconfigure(2, weight=1)

        # Nagłówek

        header = ctk.CTkFrame(
            self.main,
            fg_color="transparent",
        )
        header.grid(
            row=0,
            column=0,
            sticky="ew",
            pady=(0, 18),
        )

        header.grid_columnconfigure(0, weight=1)

        ctk.CTkLabel(
            header,
            text="MP3 MAKER",
            font=ctk.CTkFont(
                family="Arial",
                size=29,
                weight="bold",
            ),
            text_color=TEXT,
        ).grid(
            row=0,
            column=0,
            sticky="w",
        )

        ctk.CTkLabel(
            header,
            text="by adus.",
            font=ctk.CTkFont(
                size=10,
                weight="bold",
            ),
            text_color=MUTED,
        ).grid(
            row=1,
            column=0,
            sticky="w",
            pady=(3, 0),
        )

        # Globalny status

        self.status_badge = ctk.CTkLabel(
            header,
            text="● READY",
            text_color=SPOTIFY_GREEN,
            fg_color=CARD,
            corner_radius=8,
            font=ctk.CTkFont(
                size=11,
                weight="bold",
            ),
            padx=12,
            pady=8,
        )
        self.status_badge.grid(
            row=0,
            column=1,
            rowspan=2,
            sticky="e",
        )

        # Folder pobierania

        location_frame = ctk.CTkFrame(
            self.main,
            fg_color=CARD,
            corner_radius=10,
            border_width=1,
            border_color=BORDER,
        )
        location_frame.grid(
            row=1,
            column=0,
            sticky="ew",
            pady=(0, 15),
        )

        location_frame.grid_columnconfigure(0, weight=1)

        ctk.CTkLabel(
            location_frame,
            text="DOWNLOAD LOCATION",
            text_color=MUTED,
            font=ctk.CTkFont(
                size=10,
                weight="bold",
            ),
        ).grid(
            row=0,
            column=0,
            sticky="w",
            padx=13,
            pady=(9, 2),
        )

        self.location_path_label = ctk.CTkLabel(
            location_frame,
            text=str(self.download_dir),
            text_color=TEXT,
            font=ctk.CTkFont(size=11),
            anchor="w",
        )
        self.location_path_label.grid(
            row=1,
            column=0,
            sticky="ew",
            padx=13,
            pady=(0, 9),
        )

        self.create_button(
            location_frame,
            "Change folder",
            self.choose_download_folder,
            ACCENT_BLUE,
            "#3868E5",
            width=130,
            height=34,
        ).grid(
            row=0,
            column=1,
            rowspan=2,
            padx=12,
        )

        # Zakładki

        self.tabs = ctk.CTkTabview(
            self.main,
            fg_color=PANEL,
            segmented_button_fg_color="#0B1220",
            segmented_button_selected_color=ACCENT_BLUE,
            segmented_button_selected_hover_color="#3868E5",
            segmented_button_unselected_color="#0B1220",
            segmented_button_unselected_hover_color=CARD_HOVER,
            text_color=TEXT,
            corner_radius=16,
            border_width=1,
            border_color=BORDER,
        )

        self.tabs.grid(
            row=2,
            column=0,
            sticky="nsew",
        )

        self.spotify_tab = self.tabs.add("Spotify")
        self.youtube_tab = self.tabs.add("YouTube")

        self.create_spotify_tab()
        self.create_youtube_tab()

        # Stopka

        ctk.CTkLabel(
            self.main,
            text="MP3 MAKER",
            text_color="#526176",
            font=ctk.CTkFont(
                size=10,
                weight="bold",
            ),
        ).grid(
            row=3,
            column=0,
            pady=(15, 0),
        )

    # ======================================
    # FOLDER POBIERANIA
    # ======================================

    def choose_download_folder(self):

        folder = filedialog.askdirectory(
            title="Choose download folder",
            initialdir=str(self.download_dir),
            mustexist=True,
        )

        if not folder:
            return

        try:
            self.save_download_location_func(folder)

            self.download_dir = Path(folder)

            self.location_path_label.configure(
                text=str(self.download_dir),
            )

            self.add_spotify_log(
                f"Download location changed: {folder}"
            )

            messagebox.showinfo(
                "Download location",
                f"New download folder:\n\n{folder}",
            )

        except Exception as error:
            messagebox.showerror(
                "Folder error",
                str(error),
            )

    # ======================================
    # GLOBALNY STATUS
    # ======================================

    def set_badge(self, text, color):

        if hasattr(self, "status_badge"):
            self.status_badge.configure(
                text=text,
                text_color=color,
            )

    # ======================================
    # POMOCNICZE ELEMENTY GUI
    # ======================================

    def create_button(
        self,
        parent,
        text,
        command,
        color,
        hover,
        width=180,
        height=45,
    ):

        return ctk.CTkButton(
            parent,
            text=text,
            command=command,
            fg_color=color,
            hover_color=hover,
            text_color="#FFFFFF",
            font=ctk.CTkFont(
                size=13,
                weight="bold",
            ),
            corner_radius=10,
            width=width,
            height=height,
        )

    def create_section_title(
        self,
        parent,
        title,
        description,
    ):

        ctk.CTkLabel(
            parent,
            text=title,
            font=ctk.CTkFont(
                size=23,
                weight="bold",
            ),
            text_color=TEXT,
        ).pack(
            anchor="w",
            pady=(0, 5),
        )

        ctk.CTkLabel(
            parent,
            text=description,
            font=ctk.CTkFont(size=12),
            text_color=MUTED,
            wraplength=650,
            justify="left",
        ).pack(
            anchor="w",
            pady=(0, 22),
        )

    # ======================================
    # SPOTIFY TAB
    # ======================================

    def create_spotify_tab(self):

        content = ctk.CTkFrame(
            self.spotify_tab,
            fg_color="transparent",
        )
        content.pack(
            fill="both",
            expand=True,
            padx=18,
            pady=18,
        )

        self.create_section_title(
            content,
            "Spotify Downloader",
            "Wklej link do utworu, albumu lub playlisty.",
        )

        ctk.CTkLabel(
            content,
            text="SPOTIFY LINK",
            text_color=MUTED,
            font=ctk.CTkFont(
                size=10,
                weight="bold",
            ),
        ).pack(
            anchor="w",
            pady=(0, 7),
        )

        self.spotify_url = ctk.CTkEntry(
            content,
            height=48,
            corner_radius=10,
            border_width=1,
            border_color=BORDER,
            fg_color="#0B1220",
            text_color=TEXT,
            placeholder_text="https://open.spotify.com/track/...",
            placeholder_text_color="#64748B",
            font=ctk.CTkFont(size=12),
        )
        self.spotify_url.pack(
            fill="x",
            pady=(0, 13),
        )

        self.spotify_download_button = self.create_button(
            content,
            "♫   DOWNLOAD FROM SPOTIFY",
            self.on_spotify_download,
            SPOTIFY_GREEN,
            SPOTIFY_HOVER,
            width=250,
            height=46,
        )
        self.spotify_download_button.pack(
            anchor="w",
            pady=(0, 18),
        )

        # Status card

        status_card = ctk.CTkFrame(
            content,
            fg_color=CARD,
            corner_radius=12,
            border_width=1,
            border_color=BORDER,
        )
        status_card.pack(
            fill="both",
            expand=True,
        )

        status_inner = ctk.CTkFrame(
            status_card,
            fg_color="transparent",
        )
        status_inner.pack(
            fill="both",
            expand=True,
            padx=15,
            pady=13,
        )

        ctk.CTkLabel(
            status_inner,
            text="DOWNLOAD STATUS",
            text_color=MUTED,
            font=ctk.CTkFont(
                size=10,
                weight="bold",
            ),
        ).pack(
            anchor="w",
        )

        self.spotify_status = ctk.CTkLabel(
            status_inner,
            text="Ready to download",
            text_color=TEXT,
            font=ctk.CTkFont(size=13),
            anchor="w",
        )
        self.spotify_status.pack(
            fill="x",
            pady=(5, 10),
        )

        self.spotify_progress = ctk.CTkProgressBar(
            status_inner,
            height=8,
            corner_radius=10,
            progress_color=SPOTIFY_GREEN,
            fg_color="#263449",
        )
        self.spotify_progress.pack(
            fill="x",
            pady=(0, 12),
        )
        self.spotify_progress.set(0)

        ctk.CTkLabel(
            status_inner,
            text="LIVE DOWNLOAD LOG",
            text_color=MUTED,
            font=ctk.CTkFont(
                size=10,
                weight="bold",
            ),
        ).pack(
            anchor="w",
            pady=(5, 8),
        )

        self.spotify_log = ctk.CTkTextbox(
            status_inner,
            height=190,
            corner_radius=10,
            border_width=1,
            border_color=BORDER,
            fg_color="#080D16",
            text_color="#C7D2E0",
            font=ctk.CTkFont(
                family="Consolas",
                size=11,
            ),
            wrap="word",
        )
        self.spotify_log.pack(
            fill="both",
            expand=True,
            pady=(0, 10),
        )
        self.spotify_log.configure(state="disabled")

        log_buttons = ctk.CTkFrame(
            status_inner,
            fg_color="transparent",
        )
        log_buttons.pack(fill="x")

        self.create_button(
            log_buttons,
            "Clear log",
            self.clear_spotify_log,
            "#29384E",
            CARD_HOVER,
            width=110,
            height=32,
        ).pack(side="left")

        self.add_spotify_log("MP3 Maker ready.")
        self.add_spotify_log("Waiting for Spotify link...")

    # ======================================
    # YOUTUBE TAB
    # ======================================

    def create_youtube_tab(self):

        content = ctk.CTkFrame(
            self.youtube_tab,
            fg_color="transparent",
        )
        content.pack(
            fill="both",
            expand=True,
            padx=18,
            pady=18,
        )

        self.create_section_title(
            content,
            "YouTube Downloader",
            "Wklej bezpośredni link do filmu z YouTube.",
        )

        ctk.CTkLabel(
            content,
            text="YOUTUBE VIDEO LINK",
            text_color=MUTED,
            font=ctk.CTkFont(
                size=10,
                weight="bold",
            ),
        ).pack(
            anchor="w",
            pady=(0, 7),
        )

        self.youtube_url = ctk.CTkEntry(
            content,
            height=48,
            corner_radius=10,
            border_width=1,
            border_color=BORDER,
            fg_color="#0B1220",
            text_color=TEXT,
            placeholder_text="https://www.youtube.com/watch?v=...",
            placeholder_text_color="#64748B",
            font=ctk.CTkFont(size=12),
        )
        self.youtube_url.pack(
            fill="x",
            pady=(0, 15),
        )

        self.youtube_download_button = self.create_button(
            content,
            "▶   DOWNLOAD MP3",
            self.on_youtube_download,
            YOUTUBE_RED,
            YOUTUBE_HOVER,
            width=200,
            height=46,
        )
        self.youtube_download_button.pack(
            anchor="w",
            pady=(0, 25),
        )

        status_card = ctk.CTkFrame(
            content,
            fg_color=CARD,
            corner_radius=12,
            border_width=1,
            border_color=BORDER,
        )
        status_card.pack(
            fill="x",
            pady=(0, 15),
        )

        status_inner = ctk.CTkFrame(
            status_card,
            fg_color="transparent",
        )
        status_inner.pack(
            fill="x",
            padx=16,
            pady=16,
        )

        ctk.CTkLabel(
            status_inner,
            text="DOWNLOAD STATUS",
            text_color=MUTED,
            font=ctk.CTkFont(
                size=10,
                weight="bold",
            ),
        ).pack(anchor="w")

        self.youtube_status = ctk.CTkLabel(
            status_inner,
            text="Ready to download",
            text_color=TEXT,
            font=ctk.CTkFont(size=13),
            anchor="w",
        )
        self.youtube_status.pack(
            fill="x",
            pady=(7, 12),
        )

        self.youtube_progress = ctk.CTkProgressBar(
            status_inner,
            height=9,
            corner_radius=10,
            progress_color=YOUTUBE_RED,
            fg_color="#263449",
        )
        self.youtube_progress.pack(fill="x")
        self.youtube_progress.set(0)

        info_card = ctk.CTkFrame(
            content,
            fg_color="#111D2C",
            corner_radius=12,
            border_width=1,
            border_color=BORDER,
        )
        info_card.pack(
            fill="x",
            pady=(10, 0),
        )

        ctk.CTkLabel(
            info_card,
            text="MP3 OUTPUT",
            text_color=YOUTUBE_RED,
            font=ctk.CTkFont(
                size=10,
                weight="bold",
            ),
        ).pack(
            anchor="w",
            padx=15,
            pady=(13, 5),
        )

        self.youtube_info_label = ctk.CTkLabel(
            info_card,
            text=(
                "Format: MP3\n"
                "Quality: 320 kbps\n"
                f"Save location: {self.download_dir}"
            ),
            text_color=MUTED,
            font=ctk.CTkFont(size=12),
            justify="left",
            anchor="w",
        )
        self.youtube_info_label.pack(
            anchor="w",
            padx=15,
            pady=(0, 13),
        )

    # ======================================
    # SPOTIFY LIVE LOG
    # ======================================

    def add_spotify_log(self, message):

        if not hasattr(self, "spotify_log"):
            return

        timestamp = datetime.now().strftime("%H:%M:%S")
        log_message = f"[{timestamp}] {message}\n"

        self.spotify_log.configure(state="normal")
        self.spotify_log.insert("end", log_message)
        self.spotify_log.see("end")
        self.spotify_log.configure(state="disabled")

    def clear_spotify_log(self):

        self.spotify_log.configure(state="normal")
        self.spotify_log.delete("1.0", "end")
        self.spotify_log.configure(state="disabled")

        self.add_spotify_log("Log cleared.")

    # ======================================
    # SPOTIFY DOWNLOAD
    # ======================================

    def on_spotify_download(self):

        url = self.spotify_url.get().strip()

        if not url:
            messagebox.showwarning(
                "Missing link",
                "Paste a Spotify link first.",
            )
            return

        if "open.spotify.com/" not in url:
            messagebox.showwarning(
                "Invalid link",
                "This does not look like a Spotify link.",
            )
            return

        self.spotify_download_button.configure(
            state="disabled",
            text="DOWNLOADING...",
        )

        self.set_badge("● SPOTIFY DOWNLOADING", SPOTIFY_GREEN)

        self.spotify_progress.configure(mode="indeterminate")
        self.spotify_progress.start()

        self.spotify_status.configure(
            text="Starting Spotify download...",
            text_color=SPOTIFY_GREEN,
        )

        self.clear_spotify_log()
        self.add_spotify_log("Preparing Spotify download...")
        self.add_spotify_log(f"Link: {url}")
        self.add_spotify_log(f"Save location: {self.download_dir}")

        try:
            self.spotify_download_func(
                url=url,
                log_callback=self.update_spotify_log,
                finished_callback=self.spotify_finished,
                error_callback=self.spotify_error,
            )
        except Exception as error:
            self._spotify_error(str(error))

    def update_spotify_log(self, message):

        self.root.after(
            0,
            lambda: self.add_spotify_log(message),
        )

    def spotify_finished(self, message, filepath):

        self.root.after(
            0,
            lambda: self._spotify_finished(message, filepath),
        )

    def _spotify_finished(self, message, filepath):

        self.spotify_progress.stop()
        self.spotify_progress.configure(mode="determinate")
        self.spotify_progress.set(1)

        self.spotify_download_button.configure(
            state="normal",
            text="♫   DOWNLOAD FROM SPOTIFY",
        )

        self.spotify_status.configure(
            text=message,
            text_color=SPOTIFY_GREEN,
        )

        self.set_badge("● READY", SPOTIFY_GREEN)

        self.add_spotify_log("Download completed successfully!")
        self.add_spotify_log(f"Saved in: {filepath}")

        messagebox.showinfo(
            "Spotify download completed",
            f"{message}\n\nSaved in:\n{filepath}",
        )

    def spotify_error(self, error):

        self.root.after(
            0,
            lambda: self._spotify_error(error),
        )

    def _spotify_error(self, error):

        self.spotify_progress.stop()
        self.spotify_progress.configure(mode="determinate")
        self.spotify_progress.set(0)

        self.spotify_download_button.configure(
            state="normal",
            text="♫   DOWNLOAD FROM SPOTIFY",
        )

        self.spotify_status.configure(
            text="Download failed",
            text_color=YOUTUBE_RED,
        )

        self.set_badge("● ERROR", YOUTUBE_RED)

        self.add_spotify_log(f"DOWNLOAD ERROR: {error}")

        messagebox.showerror(
            "Spotify download error",
            str(error),
        )

    # ======================================
    # YOUTUBE DOWNLOAD
    # ======================================

    def on_youtube_download(self):

        url = self.youtube_url.get().strip()

        if not url:
            messagebox.showwarning(
                "Missing link",
                "Paste a YouTube link first.",
            )
            return

        if not (
            "youtube.com/" in url
            or "youtu.be/" in url
        ):
            messagebox.showwarning(
                "Invalid link",
                "This does not look like a YouTube link.",
            )
            return

        self.youtube_download_button.configure(
            state="disabled",
            text="DOWNLOADING...",
        )

        self.set_badge("● YOUTUBE DOWNLOADING", YOUTUBE_RED)

        self.youtube_progress.set(0)

        self.youtube_status.configure(
            text="Connecting to YouTube...",
            text_color=YOUTUBE_RED,
        )

        try:
            self.youtube_download_func(
                url=url,
                progress_callback=self.update_youtube_progress,
                finished_callback=self.youtube_finished,
                error_callback=self.youtube_error,
            )
        except Exception as error:
            self._youtube_error(str(error))

    def update_youtube_progress(self, percent):

        self.root.after(
            0,
            lambda: self._update_youtube_progress(percent),
        )

    def _update_youtube_progress(self, percent):

        value = max(0, min(100, percent))

        self.youtube_progress.set(value / 100)

        self.youtube_status.configure(
            text=f"Downloading audio... {value:.1f}%",
            text_color=YOUTUBE_RED,
        )

    def youtube_finished(self, message, filepath):

        self.root.after(
            0,
            lambda: self._youtube_finished(message, filepath),
        )

    def _youtube_finished(self, message, filepath):

        self.youtube_progress.set(1)

        self.youtube_download_button.configure(
            state="normal",
            text="▶   DOWNLOAD MP3",
        )

        self.youtube_status.configure(
            text=message,
            text_color=SPOTIFY_GREEN,
        )

        self.set_badge("● READY", SPOTIFY_GREEN)

        messagebox.showinfo(
            "YouTube download completed",
            f"{message}\n\nSaved in:\n{filepath}",
        )

    def youtube_error(self, error):

        self.root.after(
            0,
            lambda: self._youtube_error(error),
        )

    def _youtube_error(self, error):

        self.youtube_progress.set(0)

        self.youtube_download_button.configure(
            state="normal",
            text="▶   DOWNLOAD MP3",
        )

        self.youtube_status.configure(
            text="Download failed",
            text_color=YOUTUBE_RED,
        )

        self.set_badge("● ERROR", YOUTUBE_RED)

        messagebox.showerror(
            "YouTube download error",
            str(error),
        )
