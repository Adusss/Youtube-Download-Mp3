
import subprocess
import sys
import time
from watchdog.observers import Observer
from watchdog.events import FileSystemEventHandler


class ReloadHandler(FileSystemEventHandler):

    def __init__(self):
        self.process = None
        self.last_change = 0

    def restart_app(self):
        if self.process:
            self.process.terminate()
            try:
                self.process.wait(timeout=3)
            except subprocess.TimeoutExpired:
                self.process.kill()

        print("\nRestartuję MP3 Maker...\n")

        self.process = subprocess.Popen(
            [sys.executable, "app.py"]
        )

    def on_modified(self, event):
        if event.src_path.endswith(".py"):
            self.last_change = time.time()


handler = ReloadHandler()

observer = Observer()
observer.schedule(
    handler,
    path=".",
    recursive=False
)
observer.start()

handler.restart_app()

print("DEV MODE aktywny.")
print("Zapisz app.py lub gui.py, aby odświeżyć aplikację.")
print("CTRL+C aby zakończyć.")

try:
    while True:
        if handler.last_change:
            if time.time() - handler.last_change > 0.8:
                handler.last_change = 0
                handler.restart_app()

        time.sleep(0.2)

except KeyboardInterrupt:
    observer.stop()

    if handler.process:
        handler.process.terminate()

observer.join()
