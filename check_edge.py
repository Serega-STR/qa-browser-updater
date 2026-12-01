import subprocess
import csv
import os
from datetime import datetime

LOG_FILE = f"browsers_log_{datetime.now().strftime('%Y-%m-%d')}.csv"


def get_edge_version():
    paths = [
        r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
        r"C:\Program Files\Microsoft\Edge\Application\msedge.exe",
    ]
    for p in paths:
        try:
            result = subprocess.run(
                ["powershell", "-Command",
                 f"(Get-Item '{p}').VersionInfo.ProductVersion"],
                capture_output=True, text=True, timeout=15,
            )
            v = result.stdout.strip()
            if v:
                return v
        except Exception:
            continue
    return None


def edge_already_in_log():
    """Проверяет, есть ли уже запись Edge в CSV."""
    if not os.path.exists(LOG_FILE):
        return False
    try:
        with open(LOG_FILE, "r", encoding="utf-8-sig") as f:
            reader = csv.reader(f, delimiter=';')
            for row in reader:
                if row and row[0].strip() == "Microsoft Edge":
                    return True
    except Exception:
        pass
    return False


def main():
    print(f"=== Microsoft Edge ===")
    print(f"Дата: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")

    version = get_edge_version()
    if version is None:
        print("[ПРОПУСК] Edge не найден")
        return

    print(f"Версия: {version}")

    # Проверяем, нет ли уже записи Edge
    if edge_already_in_log():
        print("Запись Edge уже существует в логе. Пропуск.")
        return

    # Если файла нет — создаем с заголовком
    if not os.path.exists(LOG_FILE):
        with open(LOG_FILE, "w", newline="", encoding="utf-8-sig") as f:
            w = csv.writer(f, delimiter=';')
            w.writerow(["Браузер", "ID", "Было", "Стало", "Статус", "Комментарий"])

    # Дописываем строку
    with open(LOG_FILE, "a", newline="", encoding="utf-8-sig") as f:
        w = csv.writer(f, delimiter=';')
        w.writerow(["Microsoft Edge", "file", version, version, "актуально", "прочитано из файла"])

    print(f"Запись добавлена в {LOG_FILE}")


if __name__ == "__main__":
    main()