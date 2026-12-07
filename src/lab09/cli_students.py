import argparse
import sys
from pathlib import Path

# Подключаем функции из group.py (включая stats для звездочки)
from src.lab09.group import (
    ensure_storage, add_student, list_students, 
    find_students, remove_student, update_student,
    stats
)
from src.lab08.models import make_student, format_student


def main():
    parser = argparse.ArgumentParser(description="База данных студентов (CRUD)")
    
    # Общий аргумент для всех команд
    parser.add_argument(
        "--db", 
        default="data/lab09/students.csv", 
        help="Путь к файлу базы данных (по умолчанию: data/lab09/students.csv)"
    )

    subparsers = parser.add_subparsers(dest="command", required=True, help="Доступные команды")

    # 1. Команда add
    parser_add = subparsers.add_parser("add", help="Добавить студента")
    parser_add.add_argument("--fio", required=True)
    parser_add.add_argument("--birthdate", required=True)
    parser_add.add_argument("--group", required=True)
    parser_add.add_argument("--gpa", type=float, required=True)

    # 2. Команда list
    parser_list = subparsers.add_parser("list", help="Вывести список студентов")
    parser_list.add_argument("--sort", choices=["fio", "gpa"], help="Сортировка")

    # 3. Команда find
    parser_find = subparsers.add_parser("find", help="Поиск по ФИО")
    parser_find.add_argument("--q", required=True, help="Подстрока для поиска")

    # 4. Команда remove
    parser_remove = subparsers.add_parser("remove", help="Удалить студента по ФИО")
    parser_remove.add_argument("--fio", required=True)

    # 5. Команда update
    parser_update = subparsers.add_parser("update", help="Обновить данные студента")
    parser_update.add_argument("--fio", required=True, help="ФИО для поиска")
    parser_update.add_argument("--gpa", type=float)
    parser_update.add_argument("--group")
    parser_update.add_argument("--birthdate")

    # 6. Команда stats (звездочка)
    subparsers.add_parser("stats", help="Показать статистику по группе")

    args = parser.parse_args()

    # Убеждаемся, что папка и файл существуют
    ensure_storage(args.db)

    try:
        if args.command == "add":
            s = make_student(args.fio, args.birthdate, args.group, args.gpa)
            add_student(args.db, s)
            print(f"Студент {args.fio} добавлен.")

        elif args.command == "list":
            students = list_students(args.db, sort_by=args.sort)
            if not students:
                print("База данных пуста.")
            else:
                for s in students:
                    print(format_student(s))

        elif args.command == "find":
            students = find_students(args.db, args.q)
            if not students:
                print(f"Студенты по запросу '{args.q}' не найдены.")
            else:
                for s in students:
                    print(format_student(s))

        elif args.command == "remove":
            count = remove_student(args.db, args.fio)
            print(f"Удалено записей: {count}")

        elif args.command == "update":
            # Собираем только те поля, которые передал пользователь
            fields = {}
            if args.gpa is not None: fields["gpa"] = args.gpa
            if args.group is not None: fields["group"] = args.group
            if args.birthdate is not None: fields["birthdate"] = args.birthdate
            
            if not fields:
                print("Вы не указали ни одного поля для обновления (--gpa, --group, --birthdate).")
                sys.exit(1)
                
            success = update_student(args.db, args.fio, **fields)
            if success:
                print(f"Данные студента {args.fio} обновлены.")
            else:
                print(f"Студент с ФИО {args.fio} не найден.")
                sys.exit(1)

        elif args.command == "stats":
            s = stats(args.db)
            print("=== Статистика ===")
            print(f"Всего студентов: {s['count']}")
            if s['count'] > 0:
                print(f"GPA: min={s['min_gpa']:.2f}, max={s['max_gpa']:.2f}, avg={s['avg_gpa']:.2f}")
                print("Группы:")
                for g, count in s['groups'].items():
                    print(f"  {g}: {count}")
                print("Топ-5 студентов по GPA:")
                for i, top in enumerate(s['top_5_students'], 1):
                    print(f"  {i}. {top['fio']} ({top['gpa']})")

    except Exception as e:
        # Ловим ошибки валидации и выводим их в stderr
        print(f"Ошибка: {e}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()