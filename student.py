"""student.py - a Tkinter Frame for managing students"""
import tkinter as tk
from tkinter import ttk, messagebox
from tkcalendar import DateEntry
import models
from datetime import datetime

class StudentPage(tk.Frame):
    def __init__(self, parent, controller):
        super().__init__(parent, bg="#F8EDEB")   # pastel peach background
        self.controller = controller

        style = ttk.Style()
        style.configure("TButton", padding=6, font=("Arial", 10))
        style.configure("Treeview", background="#FFF1F2", fieldbackground="#FFF1F2")

        header = ttk.Label(self, text='Student Management', font=('Arial', 16, "bold"),
                           background="#F8EDEB", foreground="#333")
        header.pack(pady=8)

        form = ttk.Frame(self)
        form.pack(padx=8, pady=6, fill='x')

        ttk.Label(form, text='Roll No').grid(row=0, column=0, sticky='w')
        self.entry_roll = ttk.Entry(form); self.entry_roll.grid(row=0, column=1, sticky='ew')

        ttk.Label(form, text='Name').grid(row=1, column=0, sticky='w')
        self.entry_name = ttk.Entry(form); self.entry_name.grid(row=1, column=1, sticky='ew')

        ttk.Label(form, text='DOB').grid(row=2, column=0, sticky='w')
        self.entry_dob = DateEntry(form, date_pattern='yyyy-mm-dd')
        self.entry_dob.grid(row=2, column=1, sticky='ew')

        ttk.Label(form, text='Class').grid(row=3, column=0, sticky='w')
        self.entry_class = ttk.Entry(form); self.entry_class.grid(row=3, column=1, sticky='ew')

        ttk.Label(form, text='Address').grid(row=4, column=0, sticky='nw')
        self.text_address = tk.Text(form, height=3, width=30)
        self.text_address.grid(row=4, column=1, sticky='ew')

        for i in range(2): 
            form.columnconfigure(i, weight=1)

        btn_frame = ttk.Frame(self)
        btn_frame.pack(pady=6)

        ttk.Button(btn_frame, text='Add Student', command=self.add_student).pack(side='left', padx=4)
        ttk.Button(btn_frame, text='Update Selected', command=self.update_student).pack(side='left', padx=4)
        ttk.Button(btn_frame, text='Delete Selected', command=self.delete_student).pack(side='left', padx=4)
        ttk.Button(btn_frame, text='Go to Attendance', command=lambda: controller.show_frame('AttendancePage')).pack(side='left', padx=4)
        ttk.Button(btn_frame, text="Subjects", command=lambda: controller.show_frame('SubjectsPage')).pack(side="left", padx=4)


        # Treeview list
        self.tree = ttk.Treeview(self, columns=('id','roll','name','dob','class'), show='headings', height=8)
        self.tree.heading('id', text='ID')
        self.tree.heading('roll', text='Roll')
        self.tree.heading('name', text='Name')
        self.tree.heading('dob', text='DOB')
        self.tree.heading('class', text='Class')
        self.tree.pack(padx=8, pady=6, fill='both', expand=True)
        self.tree.bind('<<TreeviewSelect>>', self.on_select)

        self.load_students()

    # ---------------- VALIDATIONS ---------------- #

    def validate_name(self, name):
        """Name must contain only alphabets & spaces"""
        if not name.replace(" ", "").isalpha():
            return False
        return True

    def validate_dob(self, dob):
        """DOB must be before 2020"""
        limit = datetime(2020, 1, 1)
        chosen = datetime.strptime(dob, "%Y-%m-%d")
        return chosen < limit

    # ---------------- LOAD & CRUD ---------------- #

    def load_students(self):
        for r in self.tree.get_children():
            self.tree.delete(r)
        rows = models.get_all_students()

        for r in rows:
            self.tree.insert('', 'end', values=(
                r['id'], r['roll_no'], r['name'], r['dob'], r['class']
            ))

    def add_student(self):
        roll = self.entry_roll.get().strip()
        name = self.entry_name.get().strip()
        dob = self.entry_dob.get_date().isoformat()
        class_name = self.entry_class.get().strip()
        address = self.text_address.get('1.0','end').strip()

        # VALIDATION 1 — empty fields
        if not roll or not name:
            messagebox.showerror('Validation', 'Roll No and Name are required.')
            return

        # VALIDATION 2 — name letters only
        if not self.validate_name(name):
            messagebox.showerror("Invalid Name", "Name must contain only letters and spaces.")
            return

        # VALIDATION 3 — DOB < 2020
        if not self.validate_dob(dob):
            messagebox.showerror("Invalid DOB", "Student must be born before the year 2020.")
            return

        try:
            models.add_student(roll, name, dob, class_name, address)
            messagebox.showinfo('Success', 'Student added successfully!')
            self.clear_form()
            self.load_students()
        except Exception as e:
            messagebox.showerror('Error', str(e))

    def on_select(self, event):
        sel = self.tree.selection()
        if not sel:
            return

        vals = self.tree.item(sel[0])['values']
        student_id = vals[0]
        row = models.get_student_by_id(student_id)

        if not row:
            return

        self.entry_roll.delete(0,'end'); self.entry_roll.insert(0, row['roll_no'])
        self.entry_name.delete(0,'end'); self.entry_name.insert(0, row['name'])
        if row.get('dob'):
            self.entry_dob.set_date(row['dob'])
        self.entry_class.delete(0,'end'); self.entry_class.insert(0, row.get('class') or '')
        self.text_address.delete('1.0','end')
        self.text_address.insert('1.0', row.get('address') or '')

    def clear_form(self):
        self.entry_roll.delete(0,'end')
        self.entry_name.delete(0,'end')
        self.entry_class.delete(0,'end')
        self.text_address.delete('1.0','end')

    def update_student(self):
        sel = self.tree.selection()
        if not sel:
            messagebox.showwarning('Select', 'Select a student to update.')
            return

        student_id = self.tree.item(sel[0])['values'][0]
        roll = self.entry_roll.get().strip()
        name = self.entry_name.get().strip()
        dob = self.entry_dob.get_date().isoformat()
        class_name = self.entry_class.get().strip()
        address = self.text_address.get('1.0','end').strip()

        # VALIDATIONS AGAIN
        if not self.validate_name(name):
            messagebox.showerror("Invalid Name", "Name must contain only letters and spaces.")
            return

        if not self.validate_dob(dob):
            messagebox.showerror("Invalid DOB", "Student must be born before 2020.")
            return

        try:
            models.update_student(student_id, roll, name, dob, class_name, address)
            messagebox.showinfo('Updated', 'Student updated successfully!')
            self.load_students()
        except Exception as e:
            messagebox.showerror('Error', str(e))

    def delete_student(self):
        sel = self.tree.selection()
        if not sel:
            messagebox.showwarning('Select', 'Select a student to delete.')
            return

        student_id = self.tree.item(sel[0])['values'][0]
        if messagebox.askyesno('Confirm', 'Delete selected student?'):
            models.delete_student(student_id)
            self.load_students()
