from datetime import date
from typing import Optional

# Фиксированный набор ключей
STUDENT_FIELDS = ("fio", "birthdate", "group", "gpa")


def validate_student(rec: dict) -> None:
    """Проверяет готовый словарь на соответствие всем правилам."""
    # 1. Проверка ключей (ровно те, что нужно, ничего лишнего)
    if set(rec.keys()) != set(STUDENT_FIELDS):
        raise ValueError(f"Неверный набор ключей. Ожидалось: {STUDENT_FIELDS}")

    # 2. Проверка ФИО
    if not isinstance(rec["fio"], str) or not rec["fio"].strip():
        raise ValueError("ФИО должно быть непустой строкой")

    # 3. Проверка Группы
    if not isinstance(rec["group"], str) or not rec["group"].strip():
        raise ValueError("Группа должна быть непустой строкой")

    # 4. Проверка Даты
    if not isinstance(rec["birthdate"], str):
        raise ValueError("Дата рождения должна быть строкой")
    try:
        b_date = date.fromisoformat(rec["birthdate"])
    except ValueError:
        raise ValueError(f"Неверный формат даты: {rec['birthdate']}. Ожидается YYYY-MM-DD")
    
    if b_date > date.today():
        raise ValueError("Дата рождения не может быть в будущем")

    # 5. Проверка GPA
    # Важно: bool в Python является подклассом int, поэтому True нужно отсечь
    if isinstance(rec["gpa"], bool) or not isinstance(rec["gpa"], (int, float)):
        raise ValueError("GPA должно быть числом")
    if not (0 <= rec["gpa"] <= 5):
        raise ValueError("GPA должно быть в диапазоне от 0 до 5")


def make_student(fio: str, birthdate: str, group: str, gpa: float) -> dict:
    """Конструктор записи. Собирает словарь и вызывает валидацию."""
    # Приводим gpa к float, если передали int
    if isinstance(gpa, int) and not isinstance(gpa, bool):
        gpa = float(gpa)
        
    rec = {
        "fio": fio.strip() if isinstance(fio, str) else fio,
        "birthdate": birthdate,
        "group": group.strip() if isinstance(group, str) else group,
        "gpa": gpa
    }
    validate_student(rec)
    return rec


def student_age(rec: dict, today: Optional[date] = None) -> int:
    """Возвращает полных лет на дату today (или текущую дату)."""
    if today is None:
        today = date.today()
    
    b_date = date.fromisoformat(rec["birthdate"])
    age = today.year - b_date.year
    
    # Если день рождения в этом году еще не прошел, вычитаем год
    if (today.month, today.day) < (b_date.month, b_date.day):
        age -= 1
        
    return age


def format_student(rec: dict) -> str:
    """Красивый вывод: Иванов И.И. (БИВТ-26-6-1), 19 лет, GPA 4.30"""
    validate_student(rec)
    
    # Форматируем ФИО в инициалы
    fio_parts = rec["fio"].split()
    if len(fio_parts) >= 3:
        surname = fio_parts[0]
        initials = f"{fio_parts[1][0]}.{fio_parts[2][0]}."
        short_name = f"{surname} {initials}"
    else:
        short_name = rec["fio"]

    age = student_age(rec)
    
    return f"{short_name} ({rec['group']}), {age} лет, GPA {rec['gpa']:.2f}"


def student_to_dict(rec: dict) -> dict:
    """Возвращает КОПИЮ записи (не ту же самую) для сериализации."""
    validate_student(rec)
    # Создаем новый словарь-копию
    return {
        "fio": rec["fio"],
        "birthdate": rec["birthdate"],
        "group": rec["group"],
        "gpa": rec["gpa"]
    }


def student_from_dict(d: dict) -> dict:
    """Десериализация: берет ровно нужные ключи, приводит gpa к float, валидирует."""
    rec = {k: d.get(k) for k in STUDENT_FIELDS}
    
    # --- ИЗМЕНЕНИЕ ЗДЕСЬ ---
    # Если gpa пришло строкой (как из CSV), пытаемся превратить в float
    if isinstance(rec["gpa"], str):
        try:
            rec["gpa"] = float(rec["gpa"])
        except ValueError:
            pass # Если не получилось (например, ввели "abc"), валидация ниже сама упадет с ошибкой
            
    # Приводим gpa к float, если передали int
    if isinstance(rec["gpa"], int) and not isinstance(rec["gpa"], bool):
        rec["gpa"] = float(rec["gpa"])
        
    validate_student(rec)
    return rec