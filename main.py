"""Main launcher for the School Management app."""

import tkinter as tk
from tkinter import ttk
import models
from student import StudentPage
from attendance import AttendancePage
from subjects import SubjectsPage



# ------------------- PASTEL MODERN THEME -------------------- #

def apply_pastel_theme(root):
    style = ttk.Style()
    style.theme_use("default")

    # Soft gradient-like pastel background
    root.configure(bg="#F7F5FF")   # light lavender

    # ----- BUTTON STYLE -----
    style.configure(
        "TButton",
        padding=8,
        relief="flat",
        background="#FFDDE2",  # pastel pink
        foreground="#333",
        font=('Arial', 11, "bold"),
        borderwidth=0
    )
    style.map(
        "TButton",
        background=[
            ('active', '#FFCCD5'),      # darker pink on hover
            ('pressed', '#FFB3C1')
        ],
        foreground=[('active', '#111')]
    )

    # ----- LABEL STYLE -----
    style.configure(
        "TLabel",
        background="#F7F5FF",
        foreground="#333",
        font=('Arial', 12)
    )

    # ----- ENTRY STYLE -----
    style.configure(
        "TEntry",
        padding=4,
        fieldbackground="#FFFFFF",
        background="#FFFFFF",
        bordercolor="#C5C3E8",
        relief="flat"
    )

    # ----- FRAME STYLE -----
    style.configure(
        "TFrame",
        background="#F7F5FF"
    )

    # Treeview (listing table)
    style.configure(
        "Treeview",
        background="#FFF8FB",       # very pale pink
        fieldbackground="#FFF8FB",
        foreground="#333",
        bordercolor="#E5D9F2",
        rowheight=26
    )
    style.configure(
        "Treeview.Heading",
        background="#DCE7FF",      # pastel-blue header
        foreground="#333",
        relief="flat",
        font=("Arial", 11, "bold")
    )


# ---------------------- MAIN APPLICATION ---------------------- #

class MainApp(tk.Tk):
    def __init__(self):
        super().__init__()
        apply_pastel_theme(self)

        self.title(' School Management System ')
        self.geometry('900x600')

        # Card-like container
        container = ttk.Frame(self)
        container.pack(fill='both', expand=True, padx=20, pady=20)
        container.rowconfigure(0, weight=1)
        container.columnconfigure(0, weight=1)

        # initialize DB
        try:
            models.init_db()
        except Exception as e:
            print('Warning: could not initialize DB:', e)

        self.frames = {}

        pages = [
            (StudentPage, 'StudentPage'),
            (AttendancePage, 'AttendancePage'),
            (SubjectsPage, 'SubjectsPage')
        ]

        for PageClass, name in pages:
            frame = PageClass(container, self)
            self.frames[name] = frame
            frame.grid(row=0, column=0, sticky="nsew")

        self.show_frame('StudentPage')

    def show_frame(self, name):
        frame = self.frames[name]
        frame.tkraise()


if __name__ == '__main__':
    app = MainApp()
    app.mainloop()


