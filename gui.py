
import customtkinter as ctk


ctk.set_appearance_mode("Dark")
ctk.set_default_color_theme("blue")


class MP3GUI:

    def __init__(self, root, download_callback):

        self.root = root
        self.download_callback = download_callback

        self.root.title("MP3 Downloader")
        self.root.geometry("520x400")
        self.root.resizable(False, False)

        self.main_frame = ctk.CTkFrame(
            master=self.root,
            corner_radius=20,
            fg_color="#1e1e2e"
        )

        self.main_frame.pack(
            padx=20,
            pady=20,
            fill="both",
            expand=True
        )

        self.title_label = ctk.CTkLabel(
            self.main_frame,
            text="YouTube MP3 Downloader",
            font=ctk.CTkFont(
                size=18,
                weight="bold"
            ),
            text_color="white"
        )

        self.title_label.pack(
            pady=(20, 10)
        )

        self.url_entry = ctk.CTkEntry(
            self.main_frame,
            placeholder_text="Paste link...",
            width=420,
            height=40,
            fg_color="#2a2a3a",
            text_color="white",
            placeholder_text_color="#aaaaaa",
            corner_radius=10
        )

        self.url_entry.pack(
            pady=10
        )

        self.download_button = ctk.CTkButton(
            self.main_frame,
            text="Download MP3",
            width=200,
            height=40,
            fg_color="#4f46e5",
            hover_color="#3730a3",
            command=self.on_download
        )

        self.download_button.pack(
            pady=10
        )

        self.progress = ctk.CTkProgressBar(
            self.main_frame,
            width=420
        )

        self.progress.set(0)

        self.progress.pack(
            pady=(15, 5)
        )

        self.progress_label = ctk.CTkLabel(
            self.main_frame,
            text="0%",
            font=ctk.CTkFont(size=14),
            text_color="#aaaaaa"
        )

        self.progress_label.pack()

        self.status_label = ctk.CTkLabel(
            self.main_frame,
            text="",
            font=ctk.CTkFont(size=12),
            text_color="#aaaaaa",
            wraplength=420
        )

        self.status_label.pack(
            pady=(10, 5)
        )

        self.file_label = ctk.CTkLabel(
            self.main_frame,
            text="",
            font=ctk.CTkFont(size=11),
            text_color="#888888",
            wraplength=420
        )

        self.file_label.pack(
            pady=(0, 10)
        )


    def on_download(self):

        url = self.url_entry.get().strip()

        if not url:
            self.status_label.configure(
                text="❌ Paste link"
            )
            return

        self.download_button.configure(
            state="disabled",
            text="Downloading..."
        )

        self.status_label.configure(
            text="Downloading..."
        )

        self.file_label.configure(
            text=""
        )

        self.progress.set(0)

        self.progress_label.configure(
            text="0%"
        )

        self.download_callback(
            url,
            self.update_progress,
            self.download_finished,
            self.download_error
        )


    def update_progress(self, value):

        self.root.after(
            0,
            lambda: self._update_progress(value)
        )


    def _update_progress(self, value):

        self.progress.set(value)

        percent = int(value * 100)

        self.progress_label.configure(
            text=f"{percent}%"
        )


    def download_finished(self, filename, filepath):

        self.root.after(
            0,
            lambda: self._download_finished(
                filename,
                filepath
            )
        )


    def _download_finished(self, filename, filepath):

        self.progress.set(1)

        self.progress_label.configure(
            text="100%"
        )

        self.status_label.configure(
            text="✅ Download complete!",
            text_color="#4ade80"
        )

        self.file_label.configure(
            text=f"🎵 {filename}\n📁 {filepath}",
            text_color="#aaaaaa"
        )

        self.download_button.configure(
            state="normal",
            text="Download MP3"
        )


    def download_error(self, error):

        self.root.after(
            0,
            lambda: self._download_error(error)
        )


    def _download_error(self, error):

        self.status_label.configure(
            text=f"❌ Error: {error}",
            text_color="#ef4444"
        )

        self.download_button.configure(
            state="normal",
            text="Download MP3"
        )
