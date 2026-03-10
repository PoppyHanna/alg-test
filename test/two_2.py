# Завдання 1 варіант 2

import os
import shutil
import argparse

# функція для рекурсивного обходу і копіювання
def copy_and_sort(src, dest):
    try:
        for item in os.listdir(src):
            full_path = os.path.join(src, item)

            if os.path.isdir(full_path):
                # якщо це папка — йдемо глибше
                copy_and_sort(full_path, dest)
            else:
                # якщо це файл — беремо розширення
                _, ext = os.path.splitext(item)
                ext = ext.lower().strip(".") if ext else "no_ext"

                # створюємо папку для розширення
                ext_folder = os.path.join(dest, ext)
                os.makedirs(ext_folder, exist_ok=True)

                # копіюємо файл
                try:
                    shutil.copy2(full_path, os.path.join(ext_folder, item))
                    print(f"✓ {item} → {ext}/")
                except Exception as copy_err:
                    print(f"✗ Помилка копіювання {item}: {copy_err}")
    except Exception as access_err:
        print(f"✗ Помилка доступу до {src}: {access_err}")

# основна частина
def main():
    parser = argparse.ArgumentParser(description="Копіювання і сортування файлів за розширенням")
    parser.add_argument("src", help="Шлях до вихідної директорії")
    parser.add_argument("dest", nargs="?", default="dist", help="Шлях до директорії призначення (за замовчуванням dist)")
    args = parser.parse_args()

    if not os.path.exists(args.src):
        print("✗ Вихідна директорія не існує")
        return

    os.makedirs(args.dest, exist_ok=True)
    copy_and_sort(args.src, args.dest)

if __name__ == "__main__":
    main()
    