import customtkinter as ctk

ctk.set_appearance_mode("Dark")
ctk.set_default_color_theme("blue")


class MP3GUI:
    def __init__(self, root, download_callback):
        self.root = root
        self.download_callback = download_callback

        self.root.title("MP3 Downloader")
        self.root.geometry("520x340")
        self.root.resizable(False, False)

        self.main_frame = ctk.CTkFrame(
            master=self.root,
            corner_radius=20,
            fg_color="#1e1e2e"
        )
        self.main_frame.pack(padx=20, pady=20, fill="both", expand=True)

        self.title_label = ctk.CTkLabel(
            self.main_frame,
            text="YouTube MP3 Downloader",
            font=ctk.CTkFont(size=18, weight="bold"),
            text_color="white"
        )
        self.title_label.pack(pady=(20, 10))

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
        self.url_entry.pack(pady=10)

        self.download_button = ctk.CTkButton(
            self.main_frame,
            text="Download MP3",
            width=200,
            height=40,
            fg_color="#4f46e5",
            hover_color="#3730a3",
            command=self.on_download
        )
        self.download_button.pack(pady=10)

        self.progress = ctk.CTkProgressBar(self.main_frame, width=420)
        self.progress.set(0)
        self.progress.pack_forget()

        self.progress_label = ctk.CTkLabel(
            self.main_frame,
            text="0%",
            font=ctk.CTkFont(size=14),
            text_color="#aaaaaa"
        )
        self.progress_label.pack_forget()

        self.status_label = ctk.CTkLabel(
            self.main_frame,
            text="",
            font=ctk.CTkFont(size=12),
            text_color="#aaaaaa"
        )
        self.status_label.pack(pady=(5, 10))

    def on_download(self):
        url = self.url_entry.get().strip()

        if not url:
            self.status_label.configure(text="Paste link")
            return

        self.status_label.configure(text="Downloading...")

        self.progress.pack(pady=(15, 5))
        self.progress_label.pack()

        self.progress.set(0)
        self.progress_label.configure(text="0%")

        self.download_callback(url, self.update_progress)

    def update_progress(self, value):
        self.progress.set(value)
        percent = int(value * 100)
        self.progress_label.configure(text=f"{percent}%")

        if percent >= 100:
            self.status_label.configure(text="Ready")