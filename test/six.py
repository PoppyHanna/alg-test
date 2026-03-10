import os
import shutil
import tkinter as tk
from tkinter import filedialog, messagebox

def copy_files_recursively(src_dir, dest_dir):
    try:
        for item in os.listdir(src_dir):
            src_path = os.path.join(src_dir, item)

            if os.path.isdir(src_path):
                # рекурсивно заходимо у підпапку
                copy_files_recursively(src_path, dest_dir)
            else:
                _, ext = os.path.splitext(item)
                if ext == "":
                    ext = "no_ext"   # якщо файл без розширення

                ext = ext.lstrip(".")  # прибираємо крапку
                ext_dir = os.path.join(dest_dir, ext)

                os.makedirs(ext_dir, exist_ok=True)
                dest_path = os.path.join(ext_dir, item)

                try:
                    shutil.copy2(src_path, dest_path)
                    print(f"Скопійовано: {src_path} -> {dest_path}")
                except Exception as e:
                    print(f"Помилка при копіюванні {src_path}: {e}")

    except Exception as e:
        print(f"Помилка доступу до {src_dir}: {e}")


def main():
    root = tk.Tk()
    root.withdraw()  # ховаємо головне вікно

    # вибір вихідної папки
    src = filedialog.askdirectory(title="Оберіть вихідну папку з файлами")
    if not src:
        messagebox.showwarning("Відміна", "Вихідна папка не вибрана.")
        return

    # вибір папки призначення
    dest = filedialog.askdirectory(title="Оберіть папку для збереження результату")
    if not dest:
        messagebox.showwarning("Відміна", "Папка призначення не вибрана.")
        return

    copy_files_recursively(src, dest)
    messagebox.showinfo("Готово", f"Файли успішно скопійовано у:\n{dest}")


if __name__ == "__main__":
    main()
