import tkinter as tk
from tkinter import ttk, messagebox
import models

class SubjectsPage(tk.Frame):
    def __init__(self, parent, controller):
        super().__init__(parent)
        self.controller = controller

        ttk.Label(self, text="Subject Management", font=("Arial", 16)).pack(pady=10)

        form = ttk.Frame(self)
        form.pack(pady=5)

        ttk.Label(form, text="Subject Name:").grid(row=0, column=0, sticky="w")
        self.entry_name = ttk.Entry(form, width=30)
        self.entry_name.grid(row=0, column=1)

        ttk.Button(self, text="Add Subject", command=self.add_subject).pack(pady=5)

        # Table
        self.tree = ttk.Treeview(self, columns=("id", "name"), show="headings")
        self.tree.heading("id", text="ID")
        self.tree.heading("name", text="Subject Name")
        self.tree.pack(pady=10, fill="both", expand=True)

        self.tree.bind("<<TreeviewSelect>>", self.on_select)

        self.load_subjects()

        btns = ttk.Frame(self)
        btns.pack(pady=5)
        ttk.Button(btns, text="Update", command=self.update_subject).pack(side="left", padx=5)
        ttk.Button(btns, text="Delete", command=self.delete_subject).pack(side="left", padx=5)

    def load_subjects(self):
        for row in self.tree.get_children():
            self.tree.delete(row)

        rows = models.get_all_subjects()
        for r in rows:
            self.tree.insert("", "end", values=(r["id"], r["subject_name"]))

    def add_subject(self):
        name = self.entry_name.get().strip()
        if not name:
            messagebox.showerror("Error", "Enter subject name")
            return

        models.add_subject(name)
        messagebox.showinfo("Success", "Subject added")
        self.entry_name.delete(0, "end")
        self.load_subjects()

    def on_select(self, event):
        sel = self.tree.selection()
        if not sel:
            return
        values = self.tree.item(sel[0])["values"]
        self.selected_id = values[0]
        self.entry_name.delete(0, "end")
        self.entry_name.insert(0, values[1])

    def update_subject(self):
        if not hasattr(self, "selected_id"):
            messagebox.showwarning("Select", "Select a subject to update")
            return
        name = self.entry_name.get().strip()
        models.update_subject(self.selected_id, name)
        messagebox.showinfo("Updated", "Subject updated")
        self.load_subjects()

    def delete_subject(self):
        if not hasattr(self, "selected_id"):
            messagebox.showwarning("Select", "Select a subject to delete")
            return
        models.delete_subject(self.selected_id)
        messagebox.showinfo("Deleted", "Subject deleted")
        self.load_subjects()
