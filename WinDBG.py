import tkinter as tk
from tkinter import scrolledtext
import threading
import queue

class DebugWindow:
    def __init__(self, width=80, height=25, title="Debug Window"):
        self.queue = queue.Queue()
        self.thread = threading.Thread(target=self._run_window, args=(width, height, title), daemon=True)
        self.thread.start()

    def _run_window(self, width, height, title):
        self.root = tk.Tk()
        self.root.title(title)

        self.root.grid_rowconfigure(0, weight=1)
        self.root.grid_columnconfigure(0, weight=1)

        self.text_area = scrolledtext.ScrolledText(
            self.root,
            wrap=tk.WORD,
            width=width,
            height=height,
            font=("Courier", 10),
            bg="black",
            fg="lime",
            insertbackground="white"
        )
        self.text_area.grid(row=0, column=0, sticky="nsew")
        self.text_area.config(state=tk.DISABLED)

        # Schedule message polling
        self._poll_queue()
        self.root.mainloop()

    def _poll_queue(self):
        try:
            while True:
                msg = self.queue.get_nowait()
                self._append_text(msg)
        except queue.Empty:
            pass
        self.root.after(100, self._poll_queue)

    def _append_text(self, text):
        self.text_area.config(state=tk.NORMAL)
        self.text_area.insert(tk.END, text + "\n")
        self.text_area.see(tk.END)
        self.text_area.config(state=tk.DISABLED)

    def log(self, text):
        self.queue.put(text)

_debug_window_instance = DebugWindow()


def debugLog(message: str):
    _debug_window_instance.log(message)
