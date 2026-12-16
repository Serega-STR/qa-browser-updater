import subprocess
import csv
from datetime import datetime

BROWSERS = [
    ("Google Chrome", "Google.Chrome.EXE"),
    ("Yandex Browser", "Yandex.Browser"),
    ("Opera", "Opera.Opera"),
    ("Mozilla Firefox", "9NZVDKPMR9RD"),
]

LOG_FILE = f"browsers_log_{datetime.now().strftime('%Y-%m-%d')}.csv"


def check_installed(pkg_id):
    try:
        result = subprocess.run(
            ["winget", "list", "--id", pkg_id, "--exact"],
            capture_output=True, text=True, timeout=30, encoding="utf-8",
        )
        if result.returncode == 0 and pkg_id in result.stdout:
            for line in result.stdout.split('\n'):
                if pkg_id in line:
                    parts = line.split()
                    for i, part in enumerate(parts):
                        if part == pkg_id and i + 1 < len(parts):
                            return parts[i + 1]
    except Exception:
        pass
    return None


def upgrade(pkg_id):
    try:
        result = subprocess.run(
            ["winget", "upgrade", "--id", pkg_id, "--silent",
             "--accept-package-agreements", "--accept-source-agreements"],
            capture_output=True, text=True, timeout=300, encoding="utf-8",
        )
        out = (result.stdout or "") + (result.stderr or "")

        if result.returncode == 0:
            return True, "OK"

        if "No available upgrade found" in out:
            return True, "обновление не требуется"

        return False, (
            out.strip()[:500]
            + "\n  Рекомендация: попробуйте обновить браузер вручную."
        )

    except Exception as e:
        return False, (
            str(e)[:500]
            + "\n  Рекомендация: попробуйте обновить браузер вручную."
        )


def main():
    print()
    print(f"=== Обновление браузеров ===")
    print()
    print(f"Дата: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")

    rows = []
    for name, pkg_id in BROWSERS:
        print(f"--- {name} ({pkg_id}) ---")
        old_ver = check_installed(pkg_id)

        if old_ver is None:
            print("  [ПРОПУСК] Не установлен")
            rows.append([name, pkg_id, "-", "-", "пропущен", "не найден"])
            continue

        print(f"  Текущая версия: {old_ver}")
        ok, msg = upgrade(pkg_id)
        if not ok:
            print(f"  [ОШИБКА] {msg}")
            rows.append([name, pkg_id, old_ver, old_ver, "ошибка", msg])
            continue

        new_ver = check_installed(pkg_id) or old_ver
        if new_ver != old_ver:
            print(f"  [ОК] Обновлено: {old_ver} -> {new_ver}")
            rows.append([name, pkg_id, old_ver, new_ver, "обновлено", msg])
        else:
            print(f"  [ОК] Актуально: {new_ver}")
            rows.append([name, pkg_id, old_ver, new_ver, "актуально", msg])

    try:
        with open(LOG_FILE, "w", newline="", encoding="utf-8-sig") as f:
            w = csv.writer(f, delimiter=';')
            w.writerow(["Браузер", "ID", "Было", "Стало", "Статус", "Комментарий"])
            w.writerows(rows)
        print(f"\n=== Готово. Лог сохранён: {LOG_FILE} ===")
    except PermissionError:
        print(f"\n[ОШИБКА] Не удалось записать лог: файл {LOG_FILE} открыт в другой программе.")
        print("Закройте файл с логом и запустите скрипт снова.")


if __name__ == "__main__":
    main()