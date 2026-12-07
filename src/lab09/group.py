import csv
from pathlib import Path

# Импортируем функции и константы из 8-й лабы
from src.lab08.models import STUDENT_FIELDS, validate_student, student_from_dict


def ensure_storage(path: str | Path) -> None:
    """Создает файл с заголовком, если его еще нет."""
    p = Path(path)
    p.parent.mkdir(parents=True, exist_ok=True)
    if not p.exists():
        with p.open("w", newline="", encoding="utf-8") as f:
            writer = csv.writer(f)
            writer.writerow(STUDENT_FIELDS)


def load_students(path: str | Path) -> list[dict]:
    """Читает CSV и валидирует каждую запись."""
    p = Path(path)
    if not p.exists():
        return []

    students = []
    with p.open("r", newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        
        # Проверка на правильность заголовков
        if reader.fieldnames != list(STUDENT_FIELDS):
            raise ValueError(f"Неверные заголовки в CSV. Ожидалось: {STUDENT_FIELDS}")

        for row in reader:
            # student_from_dict из ЛР8 превратит gpa в float и вызовет валидацию
            try:
                student = student_from_dict(row)
                students.append(student)
            except ValueError as e:
                raise ValueError(f"Ошибка в данных CSV: {e}")
                
    return students


def save_students(path: str | Path, students: list[dict]) -> None:
    """Перезаписывает файл целиком."""
    p = Path(path)
    with p.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=STUDENT_FIELDS)
        writer.writeheader()
        writer.writerows(students)


def add_student(path: str | Path, student: dict) -> None:
    """Добавляет студента, предварительно валидируя запись."""
    validate_student(student)
    students = load_students(path)
    students.append(student)
    save_students(path, students)


def list_students(path: str | Path, sort_by: str | None = None) -> list[dict]:
    """Возвращает список студентов с опциональной сортировкой."""
    students = load_students(path)
    
    if sort_by is None:
        return students
    elif sort_by == "fio":
        return sorted(students, key=lambda s: s["fio"])
    elif sort_by == "gpa":
        return sorted(students, key=lambda s: s["gpa"], reverse=True) # По убыванию (отличники сверху)
    else:
        raise ValueError("Параметр sort_by должен быть None, 'fio' или 'gpa'")


def find_students(path: str | Path, substr: str) -> list[dict]:
    """Поиск по подстроке в ФИО без учета регистра."""
    students = load_students(path)
    substr_lower = substr.lower()
    return [s for s in students if substr_lower in s["fio"].lower()]


def remove_student(path: str | Path, fio: str) -> int:
    """Удаляет ВСЕ записи с указанным ФИО. Возвращает количество удаленных."""
    students = load_students(path)
    initial_count = len(students)
    
    # Оставляем только тех, чье ФИО не совпадает с искомым
    students = [s for s in students if s["fio"] != fio]
    
    removed_count = initial_count - len(students)
    if removed_count > 0:
        save_students(path, students)
        
    return removed_count


def update_student(path: str | Path, fio: str, **fields) -> bool:
    """Обновляет поля первой найденной записи. Возвращает True, если обновлено."""
    students = load_students(path)
    
    # Проверяем, что переданные поля существуют
    for key in fields:
        if key not in STUDENT_FIELDS:
            raise KeyError(f"Неизвестное поле: {key}")
            
    for student in students:
        if student["fio"] == fio:
            # Обновляем поля
            for key, value in fields.items():
                student[key] = value
            
            # Валидируем результат (например, если gpa стал строкой или вышел за пределы)
            validate_student(student)
            save_students(path, students)
            return True
            
    return False
def stats(path: str | Path) -> dict:
    """Собирает аналитику по базе данных (звездочка)."""
    students = load_students(path)
    if not students:
        return {
            "count": 0, "min_gpa": None, "max_gpa": None, "avg_gpa": None,
            "groups": {}, "top_5_students": []
        }

    gpas = [s["gpa"] for s in students]
    
    # Считаем количество студентов в каждой группе
    groups_count = {}
    for s in students:
        g = s["group"]
        groups_count[g] = groups_count.get(g, 0) + 1

    # Сортируем по GPA для топа
    sorted_by_gpa = sorted(students, key=lambda s: s["gpa"], reverse=True)
    top_5 = [{"fio": s["fio"], "gpa": s["gpa"]} for s in sorted_by_gpa[:5]]

    return {
        "count": len(students),
        "min_gpa": min(gpas),
        "max_gpa": max(gpas),
        "avg_gpa": sum(gpas) / len(gpas),
        "groups": groups_count,
        "top_5_students": top_5
    }