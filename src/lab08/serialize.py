import json
from pathlib import Path

# Импортируем наши функции из models.py
from src.lab08.models import student_to_dict, student_from_dict


def students_to_json(students: list[dict], path: str | Path) -> None:
    """Сохраняет список записей в JSON (массив объектов)."""
    p = Path(path)
    p.parent.mkdir(parents=True, exist_ok=True)
    
    # Превращаем каждую запись в чистый словарь для сериализации
    data = [student_to_dict(s) for s in students]
    
    with p.open("w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)


def students_from_json(path: str | Path) -> list[dict]:
    """Читает JSON-массив и валидирует каждую запись.
    
    Политика: skip (пропускать битые записи с предупреждением).
    """
    p = Path(path)
    with p.open("r", encoding="utf-8") as f:
        data = json.load(f)
        
    if not isinstance(data, list):
        raise ValueError("Ожидался JSON-массив")

    valid_students = []
    skipped_count = 0

    for i, item in enumerate(data):
        try:
            # student_from_dict сам вызовет валидацию и выкинет ValueError, если что-то не так
            rec = student_from_dict(item)
            valid_students.append(rec)
        except Exception as e:
            # Политика SKIP: выводим предупреждение и идем дальше
            skipped_count += 1
            print(f"Предупреждение: запись #{i} ({item.get('fio', 'Без имени')}) пропущена. Причина: {e}")
            
            # Если бы мы хотели политику STRICT, мы бы написали:
            # raise ValueError(f"Ошибка в записи #{i}: {e}")

    if skipped_count > 0:
        print(f"Итого пропущено битых записей: {skipped_count}")

    return valid_students