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


def main():
    print(f"=== Microsoft Edge ===")
    print(f"Дата: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")

    version = get_edge_version()
    if version is None:
        print("[ПРОПУСК] Edge не найден")
        return

    print(f"Версия: {version}")

    # Читаем существующий CSV (если есть)
    existing_rows = []
    if os.path.exists(LOG_FILE):
        try:
            with open(LOG_FILE, "r", encoding="utf-8-sig") as f:
                reader = csv.reader(f, delimiter=';')
                for row in reader:
                    # Пропускаем старую строку Edge — заменим её новой
                    if row and row[0].strip() == "Microsoft Edge":
                        continue
                    existing_rows.append(row)
        except Exception:
            existing_rows = []

    # Открываем файл на перезапись и пишем всё заново
    with open(LOG_FILE, "w", newline="", encoding="utf-8-sig") as f:
        w = csv.writer(f, delimiter=';')
        # Если файл был пустой или его не было — добавляем заголовок
        if not existing_rows:
            w.writerow(["Браузер", "ID", "Было", "Стало", "Статус", "Комментарий"])
        else:
            w.writerows(existing_rows)
        # Дописываем свежую строку Edge
        w.writerow(["Microsoft Edge", "file", version, version, "актуально", "прочитано из файла"])

    print(f"Запись Edge обновлена в {LOG_FILE}")


if __name__ == "__main__":
    main()