import os
import shutil
import tkinter as tk
from tkinter import Tk, filedialog, Entry, messagebox
from multiprocessing import Process

#Відображення шлях до папки
def choose_folder(entry: Entry):
    folder_path = filedialog.askdirectory()
    if folder_path:
        entry.delete(0, tk.END)
        entry.insert(0, folder_path)

#Створення архіву
def archive_folder(parent_path: str, folder_name: str):
    folder_path = os.path.join(parent_path, folder_name)
    if os.path.isdir(folder_path):  # Якщо елемент є папкою
        shutil.make_archive(
            base_name=folder_path,  # шлях і назва архіву
            format="zip",       # Формат архіву
            root_dir=parent_path,   # Батьківська директорія
            base_dir=folder_name    # Сама папка для архівування
        )
        messagebox.showinfo("Готово!", f"Папка '{folder_name}' заархівована!")

#Паралельне архіювання
def archiving(entry: Entry):
    opened_dir_path = entry.get().strip()
    processes = []
    for included_element_name in os.listdir(opened_dir_path):
        included_element_path = os.path.join(opened_dir_path, included_element_name)
        if os.path.isdir(included_element_path):
            p = Process(
                target=archive_folder,
                args=(opened_dir_path, included_element_name)
            )
            processes.append(p)
            p.start()
#Створення вікна
def create_window():
    root = Tk()
    root.title("Archiver - Parallel ZIP")
    root.geometry("600x100")
    frame = tk.Frame(root, padx=12, pady=12)
    frame.pack(fill="both", expand=True)
    label = Entry(frame, width=60)
    label.grid(row=0, column=0, padx=5, pady=5)
    btn_open = tk.Button(frame, text="Обрати папку",
                         command=lambda: choose_folder(label))
    btn_open.grid(row=0, column=1, padx=5)
    btn_archive = tk.Button(
        frame, text="Архівувати",
        command=lambda: archiving(label)
    )
    btn_archive.grid(row=1, column=0, columnspan=2, pady=10)
    root.mainloop()

if __name__ == "__main__":
    create_window()
