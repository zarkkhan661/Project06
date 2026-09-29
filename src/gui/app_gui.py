import tkinter as tk
import matplotlib.pyplot as plt
import csv

from tkinter import ttk, messagebox

from models.task import Task
from services.parser import Parser
from services.storage import Storage
from services.analytics import Analytics
from services.holiday_api import HolidayAPI
from utils.helpers import generate_task_id


class PlannerGUI:

    def __init__(self, root):

        self.root = root
        self.root.title("Smart Academic Planner")
        self.root.geometry("950x650")

        self.storage = Storage()
        self.parser = Parser()
        self.analytics = Analytics()
        self.holiday_api = HolidayAPI()

        self.tasks = self.storage.load_tasks()

        self.build_gui()
        self.refresh_tasks()

    # ---------------- GUI SETUP ----------------

    def build_gui(self):

        title = tk.Label(
            self.root,
            text="Smart Academic Planner",
            font=("Arial", 18, "bold")
        )
        title.pack(pady=10)

        # Input field (natural language)
        self.input_entry = tk.Entry(self.root, width=60)
        self.input_entry.pack(pady=5)

        # Priority selector
        self.priority_var = tk.StringVar(value="Medium")

        priorities = ttk.Combobox(
            self.root,
            textvariable=self.priority_var,
            values=["Low", "Medium", "High", "Urgent"],
            state="readonly"
        )
        priorities.pack(pady=5)

        # ---------------- SEARCH ----------------
        search_frame = tk.Frame(self.root)
        search_frame.pack(pady=5)

        self.search_entry = tk.Entry(search_frame, width=40)
        self.search_entry.grid(row=0, column=0, padx=5)

        tk.Button(
            search_frame,
            text="Search",
            command=self.search_task
        ).grid(row=0, column=1, padx=5)

        tk.Button(
            search_frame,
            text="Reset",
            command=self.refresh_tasks
        ).grid(row=0, column=2, padx=5)

        # ---------------- BUTTONS ----------------
        button_frame = tk.Frame(self.root)
        button_frame.pack(pady=10)

        tk.Button(
            button_frame,
            text="Add Task",
            width=12,
            command=self.add_task
        ).grid(row=0, column=0, padx=5)

        tk.Button(
            button_frame,
            text="Delete",
            width=12,
            command=self.delete_task
        ).grid(row=0, column=1, padx=5)

        tk.Button(
            button_frame,
            text="Complete",
            width=12,
            command=self.complete_task
        ).grid(row=0, column=2, padx=5)

        tk.Button(
            button_frame,
            text="Edit",
            width=12,
            command=self.edit_task
        ).grid(row=0, column=3, padx=5)

        tk.Button(
            button_frame,
            text="Analytics",
            width=12,
            command=self.show_analytics
        ).grid(row=0, column=4, padx=5)

        tk.Button(
            button_frame,
            text="Export CSV",
            width=12,
            command=self.export_csv
        ).grid(row=0, column=5, padx=5)

        # ---------------- TABLE ----------------
        columns = ("ID", "Title", "Date", "Time", "Priority", "Status")

        self.tree = ttk.Treeview(
            self.root,
            columns=columns,
            show="headings",
            height=18
        )

        for col in columns:
            self.tree.heading(col, text=col)
            self.tree.column(col, width=130, anchor="center")

        self.tree.pack(fill="both", expand=True, pady=10)

    # ---------------- DISPLAY ----------------

    def refresh_tasks(self):

        self.tree.delete(*self.tree.get_children())

        for task in self.tasks:

            status = "Done" if task.completed else "Pending"

            self.tree.insert(
                "",
                tk.END,
                values=(
                    task.task_id,
                    task.title,
                    task.due_date,
                    task.due_time,
                    task.priority,
                    status
                )
            )

    # ---------------- ADD TASK ----------------

    def add_task(self):

        text = self.input_entry.get().strip()

        if not text:
            messagebox.showerror("Error", "Enter a task")
            return

        try:

            parsed = self.parser.parse(text)

            task = Task(
                generate_task_id(self.tasks),
                parsed["title"],
                parsed["date"],
                parsed["time"],
                self.priority_var.get(),
                False
            )

            holiday, name = self.holiday_api.is_holiday(task.due_date)

            if holiday:
                messagebox.showwarning("Holiday Warning", f"{name} on {task.due_date}")

            self.tasks.append(task)
            self.storage.save_tasks(self.tasks)

            self.refresh_tasks()
            self.input_entry.delete(0, tk.END)

        except Exception as e:
            messagebox.showerror("Error", str(e))

    # ---------------- DELETE ----------------

    def delete_task(self):

        selected = self.tree.selection()

        if not selected:
            messagebox.showerror("Error", "Select a task")
            return

        item = self.tree.item(selected[0])
        task_id = item["values"][0]

        self.tasks = [t for t in self.tasks if t.task_id != task_id]

        self.storage.save_tasks(self.tasks)
        self.refresh_tasks()

    # ---------------- COMPLETE ----------------

    def complete_task(self):

        selected = self.tree.selection()

        if not selected:
            messagebox.showerror("Error", "Select a task")
            return

        item = self.tree.item(selected[0])
        task_id = item["values"][0]

        for task in self.tasks:
            if task.task_id == task_id:
                task.completed = True

        self.storage.save_tasks(self.tasks)
        self.refresh_tasks()

    # ---------------- EDIT TASK ----------------

    def edit_task(self):

        selected = self.tree.selection()

        if not selected:
            messagebox.showerror("Error", "Select a task to edit")
            return

        new_text = self.input_entry.get().strip()

        if not new_text:
            messagebox.showerror("Error", "Enter new task text")
            return

        item = self.tree.item(selected[0])
        task_id = item["values"][0]

        try:

            parsed = self.parser.parse(new_text)

            for task in self.tasks:
                if task.task_id == task_id:
                    task.title = parsed["title"]
                    task.due_date = parsed["date"]
                    task.due_time = parsed["time"]

            self.storage.save_tasks(self.tasks)
            self.refresh_tasks()

        except Exception as e:
            messagebox.showerror("Error", str(e))

    # ---------------- SEARCH ----------------

    def search_task(self):

        keyword = self.search_entry.get().lower()

        filtered = [
            t for t in self.tasks
            if keyword in t.title.lower()
        ]

        self.tree.delete(*self.tree.get_children())

        for task in filtered:

            status = "Done" if task.completed else "Pending"

            self.tree.insert(
                "",
                tk.END,
                values=(
                    task.task_id,
                    task.title,
                    task.due_date,
                    task.due_time,
                    task.priority,
                    status
                )
            )

    # ---------------- ANALYTICS ----------------

    def show_analytics(self):

        completed = self.analytics.completed_tasks(self.tasks)
        pending = self.analytics.pending_tasks(self.tasks)
        rate = self.analytics.completion_rate(self.tasks)

        plt.figure(figsize=(5, 5))
        plt.pie([completed, pending], labels=["Completed", "Pending"], autopct="%1.1f%%")
        plt.title(f"Completion Rate: {rate}%")
        plt.show()

    # ---------------- EXPORT CSV ----------------

    def export_csv(self):

        try:

            with open("tasks_export.csv", "w", newline="") as file:

                writer = csv.writer(file)

                writer.writerow(["ID", "Title", "Date", "Time", "Priority", "Status"])

                for t in self.tasks:
                    writer.writerow([
                        t.task_id,
                        t.title,
                        t.due_date,
                        t.due_time,
                        t.priority,
                        "Done" if t.completed else "Pending"
                    ])

            messagebox.showinfo("Success", "Exported to tasks_export.csv")

        except Exception as e:
            messagebox.showerror("Error", str(e))