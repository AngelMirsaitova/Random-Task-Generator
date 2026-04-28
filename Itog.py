import tkinter as tk
from tkinter import messagebox, ttk
import random
import json
import os

# --- Константы ---
HISTORY_FILE = "tasks.json"
DEFAULT_TASKS = [
    {"text": "Прочитать статью", "type": "учёба"},
    {"text": "Сделать зарядку", "type": "спорт"},
    {"text": "Написать отчёт", "type": "работа"},
]

# --- Загрузка истории ---
def load_history():
    if os.path.exists(HISTORY_FILE):
        with open(HISTORY_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    return []

# --- Сохранение истории ---
def save_history(history):
    with open(HISTORY_FILE, "w", encoding="utf-8") as f:
        json.dump(history, f, ensure_ascii=False, indent=2)

# --- Генерация задачи ---
def generate_task():
    task = random.choice(DEFAULT_TASKS)
    history.append(task)
    save_history(history)
    update_history_list()
    task_label.config(text=f"Задача: {task['text']} ({task['type']})")

# --- Обновление списка истории ---
def update_history_list():
    selected_type = filter_var.get()
    filtered = history if selected_type == "Все" else [t for t in history if t["type"] == selected_type]
    history_list.delete(0, tk.END)
    for t in filtered:
        history_list.insert(tk.END, f"{t['text']} ({t['type']})")

# --- Главное окно ---
root = tk.Tk()
root.title("Random Task Generator")
root.geometry("500x400")

history = load_history()

# Виджеты
task_label = tk.Label(root, text="Нажмите кнопку для генерации задачи", font=("Arial", 12))
task_label.pack(pady=10)

generate_btn = tk.Button(root, text="Сгенерировать задачу", command=generate_task)
generate_btn.pack(pady=5)

# Фильтр по типу задачи
filter_var = tk.StringVar(value="Все")
filter_frame = tk.Frame(root)
filter_frame.pack(pady=10)
tk.Label(filter_frame, text="Фильтр по типу:").pack(side=tk.LEFT)
for t in ["Все", "учёба", "спорт", "работа"]:
    tk.Radiobutton(filter_frame, text=t, variable=filter_var, value=t, command=update_history_list).pack(side=tk.LEFT)

# История задач
history_frame = tk.Frame(root)
history_frame.pack(pady=10, fill=tk.BOTH, expand=True)
history_scroll = tk.Scrollbar(history_frame)
history_scroll.pack(side=tk.RIGHT, fill=tk.Y)
history_list = tk.Listbox(history_frame, yscrollcommand=history_scroll.set, width=60, height=10)
history_list.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
history_scroll.config(command=history_list.yview)

update_history_list()

root.mainloop()
