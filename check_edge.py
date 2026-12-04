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
    print()
    print(f"=== Обновление сведений о Microsoft Edge ===")
    print()
    print(f"Дата: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")

    version = get_edge_version()
    if version is None:
        print("[ПРОПУСК] Edge не найден")
        return

    print(f"Версия: {version}")
    edge_row = ["Microsoft Edge", "file", version, version, "актуально", "прочитано из файла"]

    if not os.path.exists(LOG_FILE):
        with open(LOG_FILE, "w", newline="", encoding="utf-8-sig") as f:
            w = csv.writer(f, delimiter=';')
            w.writerow(["Браузер", "ID", "Было", "Стало", "Статус", "Комментарий"])
            w.writerow(edge_row)
        print(f"Создан новый лог: {LOG_FILE}")
        return

    with open(LOG_FILE, "r", encoding="utf-8-sig") as f:
        rows = list(csv.reader(f, delimiter=';'))

    replaced = False
    for i, row in enumerate(rows):
        if row and row[0].strip() == "Microsoft Edge":
            rows[i] = edge_row
            replaced = True
            break

    if not replaced:
        rows.append(edge_row)

    try:
        with open(LOG_FILE, "w", newline="", encoding="utf-8-sig") as f:
            csv.writer(f, delimiter=';').writerows(rows)
        print(f"Строка Edge {'обновлена' if replaced else 'добавлена'} в {LOG_FILE}")
        print()
    except PermissionError:
        print()
        print(f"[ОШИБКА] Не удалось записать лог: файл {LOG_FILE} открыт в другой программе.")
        print("Закройте файл и запустите скрипт снова.")
        print()


if __name__ == "__main__":
    main()