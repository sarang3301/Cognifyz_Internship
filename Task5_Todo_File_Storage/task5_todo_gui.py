import json
import os
import tkinter as tk
from tkinter import ttk, messagebox

FOLDER = os.path.dirname(os.path.abspath(__file__))
FILENAME = os.path.join(FOLDER, "tasks.txt")

BG, CARD, FIELD = "#0f172a", "#1e293b", "#334155"
TEXT, MUTED, ACCENT = "#f8fafc", "#94a3b8", "#6366f1"
FONT = "Segoe UI"
tasks = []


def load_tasks():
    try:
        with open(FILENAME, "r", encoding="utf-8") as file:
            return json.load(file)
    except FileNotFoundError:
        return []
    except ValueError:   # damaged file content
        os.replace(FILENAME, FILENAME + ".bak")
        messagebox.showwarning("Damaged file", "Backup made. Starting empty.")
        return []
    except OSError as error:
        messagebox.showerror("Load failed", str(error))
        raise SystemExit(1)


def save_tasks():
    try:
        with open(FILENAME, "w", encoding="utf-8") as file:
            json.dump(tasks, file, indent=4)
    except OSError as error:
        messagebox.showerror("Save failed", str(error))


def clear_fields():
    title_entry.delete(0, tk.END)
    desc_entry.delete(0, tk.END)


def refresh_list():
    table.delete(*table.get_children())
    for index, task in enumerate(tasks):
        status = "✔ Done" if task["done"] else "● Pending"
        tag = "done" if task["done"] else "pending"
        table.insert("", tk.END, iid=str(index), tags=(tag,),
                     values=(task["title"], task.get("description", ""), status))
    done = sum(task["done"] for task in tasks)
    counter.config(text=f"{len(tasks)} tasks  •  {done} completed  •  Auto-saved to tasks.txt")
    clear_fields()


def save_and_refresh():
    save_tasks()
    refresh_list()


def selected_index():
    selection = table.selection()
    if not selection:
        messagebox.showwarning("No task", "Please select a task first.")
        return None
    return int(selection[0])


def fill_fields(event):
    selection = table.selection()
    if selection:
        task = tasks[int(selection[0])]
        clear_fields()
        title_entry.insert(0, task["title"])
        desc_entry.insert(0, task.get("description", ""))


def add_task():
    title = title_entry.get().strip()
    if not title:
        messagebox.showwarning("Missing title", "Title cannot be empty.")
        return
    tasks.append({"title": title,
                  "description": desc_entry.get().strip(),
                  "done": False})
    save_and_refresh()


def update_task():
    index = selected_index()
    if index is None:
        return
    title = title_entry.get().strip()
    if not title:
        messagebox.showwarning("Missing title", "Title cannot be empty.")
        return
    tasks[index]["title"] = title
    tasks[index]["description"] = desc_entry.get().strip()
    save_and_refresh()


def toggle_done():
    index = selected_index()
    if index is None:
        return
    tasks[index]["done"] = not tasks[index]["done"]
    save_and_refresh()


def delete_task():
    index = selected_index()
    if index is None:
        return
    if messagebox.askyesno("Delete", "Delete this task?"):
        tasks.pop(index)
        save_and_refresh()


def make_entry(parent, label):
    tk.Label(parent, text=label, bg=CARD, fg=MUTED,
             font=(FONT, 10)).pack(anchor="w")
    entry = tk.Entry(parent, bg=FIELD, fg=TEXT, insertbackground=TEXT,
                     relief="flat", font=(FONT, 12))
    entry.pack(fill="x", ipady=7, pady=(3, 10))
    return entry


window = tk.Tk()
window.title("My Saved To-Do List")
window.geometry("780x600")
window.minsize(650, 500)
window.configure(bg=BG)

tk.Label(window, text="💾 My Saved To-Do List", bg=BG, fg=TEXT,
         font=(FONT, 22, "bold")).pack(anchor="w", padx=25, pady=(20, 0))
counter = tk.Label(window, bg=BG, fg=MUTED, font=(FONT, 10))
counter.pack(anchor="w", padx=28)

card = tk.Frame(window, bg=CARD, padx=18, pady=14)
card.pack(fill="x", padx=25, pady=15)
title_entry = make_entry(card, "Task title")
desc_entry = make_entry(card, "Description")

buttons = tk.Frame(card, bg=CARD)
buttons.pack(anchor="w")
for text, color, action in [
    ("+ Add", ACCENT, add_task),
    ("Update", "#0284c7", update_task),
    ("Done / Undo", "#16a34a", toggle_done),
    ("Delete", "#dc2626", delete_task),
]:
    tk.Button(buttons, text=text, command=action, bg=color, fg="white",
              activebackground=FIELD, activeforeground="white",
              relief="flat", cursor="hand2", font=(FONT, 10, "bold"),
              padx=16, pady=5).pack(side="left", padx=(0, 10))

style = ttk.Style()
style.theme_use("clam")
style.configure("Treeview", background=CARD, fieldbackground=CARD,
                foreground=TEXT, rowheight=34, borderwidth=0, font=(FONT, 10))
style.configure("Treeview.Heading", background=FIELD, foreground=TEXT,
                relief="flat", padding=8, font=(FONT, 10, "bold"))
style.map("Treeview", background=[("selected", ACCENT)],
          foreground=[("selected", "white")])
style.map("Treeview.Heading", background=[("active", FIELD)])

table = ttk.Treeview(window, columns=("title", "desc", "status"),
                     show="headings", selectmode="browse")
for column, heading, width in [("title", "Title", 220),
                               ("desc", "Description", 340),
                               ("status", "Status", 110)]:
    table.heading(column, text=heading, anchor="w")
    table.column(column, width=width, anchor="w")
table.tag_configure("done", foreground="#4ade80")
table.tag_configure("pending", foreground="#fbbf24")
table.pack(fill="both", expand=True, padx=25, pady=(0, 20))
table.bind("<<TreeviewSelect>>", fill_fields)
title_entry.bind("<Return>", lambda event: add_task())

tasks = load_tasks()
refresh_list()
title_entry.focus()
window.mainloop()