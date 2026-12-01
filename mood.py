import json
import os
import datetime

DATA_FILE = "mood.json"

MOODS = {
    1: "😞 Очень плохо",
    2: "🙁 Плохо",
    3: "😐 Нормально",
    4: "🙂 Хорошо",
    5: "😄 Отлично",
}


def load_entries():
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    return []


def save_entries(entries):
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(entries, f, ensure_ascii=False, indent=2)


def add_entry(entries):
    print("\nОцените день от 1 до 5:")
    for k, v in MOODS.items():
        print(f"  {k}) {v}")

    while True:
        try:
            rating = int(input("Ваша оценка: "))
            if rating in MOODS:
                break
        except ValueError:
            pass
        print("Введите число от 1 до 5!")

    comment = input("Комментарий (необязательно): ").strip()

    entry = {
        "date": datetime.datetime.now().isoformat(timespec="seconds"),
        "rating": rating,
        "mood": MOODS[rating],
        "comment": comment,
    }
    entries.append(entry)
    save_entries(entries)
    print("Запись сохранена!")


def show_stats(entries):
    if not entries:
        print("\nЗаписей пока нет.")
        return

    total = len(entries)
    avg = sum(e["rating"] for e in entries) / total

    print(f"\nВсего записей: {total}")
    print(f"Средняя оценка: {avg:.2f} из 5")

    print("\nПоследние 5 записей:")
    for e in entries[-5:]:
        comment = f" — {e['comment']}" if e["comment"] else ""
        print(f"  {e['date']}: {e['mood']}{comment}")


def main():
    entries = load_entries()

    while True:
        print("\n=== Дневник настроения ===")
        print("1) Добавить запись")
        print("2) Показать статистику")
        print("3) Выйти")

        choice = input("Выберите пункт: ").strip()

        if choice == "1":
            add_entry(entries)
        elif choice == "2":
            show_stats(entries)
        elif choice == "3":
            print("До встречи!")
            break
        else:
            print("Неверный пункт меню.")


if __name__ == "__main__":
    main()