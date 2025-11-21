"""attendance.py - a Tkinter Frame for marking and viewing attendance"""
import tkinter as tk
from tkinter import ttk, messagebox
from tkcalendar import DateEntry
import models
from datetime import date

class AttendancePage(tk.Frame):
    def __init__(self, parent, controller):
        super().__init__(parent)
        header = ttk.Label(self, text='Attendance', font=('Arial', 14))
        header.pack(pady=8)

        top = ttk.Frame(self)
        top.pack(padx=8, pady=6, fill='x')

        ttk.Label(top, text='Date').grid(row=0, column=0, sticky='w')
        self.date_entry = DateEntry(top, date_pattern='yyyy-mm-dd'); self.date_entry.grid(row=0, column=1, sticky='w')

        ttk.Button(top, text='Load Students', command=self.load_students).grid(row=0, column=2, padx=6)
        ttk.Button(top, text='Back to Students', command=lambda: controller.show_frame('StudentPage')).grid(row=0, column=3, padx=6)

        # table of students with status dropdowns
        self.canvas = tk.Canvas(self)
        self.scroll = ttk.Scrollbar(self, orient='vertical', command=self.canvas.yview)
        self.inner = ttk.Frame(self.canvas)
        self.inner.bind('<Configure>', lambda e: self.canvas.configure(scrollregion=self.canvas.bbox('all')))
        self.canvas.create_window((0,0), window=self.inner, anchor='nw')
        self.canvas.configure(yscrollcommand=self.scroll.set, height=300)

        self.canvas.pack(side='left', fill='both', expand=True, padx=(8,0))
        self.scroll.pack(side='right', fill='y', padx=(0,8))

        self.checkrows = []  # list of dicts: {'id':..., 'name':..., 'status_var':tk.StringVar}
        self.load_students()

        btn_frame = ttk.Frame(self)
        btn_frame.pack(pady=6)
        ttk.Button(btn_frame, text='Save Attendance', command=self.save_attendance).pack()

    def load_students(self):
        # clear inner frame
        for w in self.inner.winfo_children(): w.destroy()
        self.checkrows.clear()
        rows = models.get_all_students()
        if not rows:
            ttk.Label(self.inner, text='No students yet. Add students first.').pack()
            return
        # header
        ttk.Label(self.inner, text='Roll', width=10).grid(row=0, column=0, padx=4, sticky='w')
        ttk.Label(self.inner, text='Name', width=30).grid(row=0, column=1, padx=4, sticky='w')
        ttk.Label(self.inner, text='Status', width=15).grid(row=0, column=2, padx=4, sticky='w')
        # create rows
        for i, r in enumerate(rows, start=1):
            sid = r['id']
            ttk.Label(self.inner, text=r['roll_no']).grid(row=i, column=0, padx=4, sticky='w')
            ttk.Label(self.inner, text=r['name']).grid(row=i, column=1, padx=4, sticky='w')
            status_var = tk.StringVar(value='Present')
            cb = ttk.Combobox(self.inner, textvariable=status_var, values=['Present','Absent','Late'], width=10)
            cb.grid(row=i, column=2, padx=4)
            self.checkrows.append({'id': sid, 'name': r['name'], 'status_var': status_var})

    def save_attendance(self):
        target_date = self.date_entry.get_date().isoformat()
        for r in self.checkrows:
            sid = r['id']
            status = r['status_var'].get()
            models.mark_attendance(sid, target_date, status, remarks=None)
        messagebox.showinfo('Saved', f'Attendance saved for {target_date}.')

    def view_attendance_for_date(self, on_date):
        rows = models.get_attendance_by_date(on_date)
        # return a list of dicts for further handling (not used directly here)
        return rows