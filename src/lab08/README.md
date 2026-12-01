# Лабораторная работа №8: Модель данных без классов

## Описание
В рамках работы реализована модель `Student` в виде словаря с фиксированным набором ключей, а также функции для валидации, форматирования и сериализации в JSON.

## Структура записи `Student`
Запись представляет собой словарь с ключами `STUDENT_FIELDS = ("fio", "birthdate", "group", "gpa")`:
- `fio` (str) — ФИО, непустая строка.
- `birthdate` (str) — дата в формате YYYY-MM-DD, должна существовать.
- `group` (str) — номер группы, непустая строка.
- `gpa` (float) — средний балл от 0 до 5 (int приводится к float).

## Описание функций (`models.py`)
- `make_student(...)` — конструктор, собирает словарь и сразу вызывает валидацию. Если данные неверные — `ValueError`.
- `validate_student(rec)` — проверяет набор ключей (ровно 4 нужных), типы данных, диапазон gpa и реальность даты.
- `student_age(rec, today=None)` — считает полных лет, учитывая, прошел ли уже день рождения в текущем году.
- `format_student(rec)` — возвращает строку вида `Иванов И.И. (БИВТ-26-6-1), 19 лет, GPA 4.30`.
- `student_to_dict(rec)` — возвращает **копию** словаря для сериализации.
- `student_from_dict(d)` — берет из словаря только нужные ключи, приводит `gpa` к float и валидирует.

## Сериализация (`serialize.py`)
- `students_to_json(students, path)` — сохраняет список записей в JSON (массив объектов, `ensure_ascii=False`, `indent=2`).
- `students_from_json(path)` — читает JSON и валидирует каждую запись.

### Политика обработки битых записей
В функции `students_from_json` реализована политика **`skip`**. 
Если запись не проходит валидацию (например, неверная дата или gpa > 5), программа не падает, а выводит предупреждение в консоль (`запись #N пропущена. Причина: ...`) и пропускает её. Валидные записи при этом загружаются успешно. В конце выводится общее количество пропущенных записей.

## Примеры запуска

**1. Загрузка корректных данных:**
python -c "from src.lab08.serialize import students_from_json; from src.lab08.models import format_student; students = students_from_json('data/lab08/students_input.json'); [print(format_student(s)) for s in students]"

**2. Проверка битых данных (политика skip):**
python -c "from src.lab08.serialize import students_from_json; students_from_json('data/lab08/students_bad.json')"

**3. Сохранение новой записи:**
python -c "from src.lab08.models import make_student; from src.lab08.serialize import students_to_json; s = make_student('Смирнов Алексей Викторович', '2008-01-15', 'БИВТ-26-6-3', 4.8); students_to_json([s], 'data/lab08/students_output.json')"

## Примеры JSON

**До (входной `students_input.json`):**
[
  {
    "fio": "Иванов Иван Иванович",
    "birthdate": "2007-05-14",
    "group": "БИВТ-26-6-1",
    "gpa": 4.3
  }
]

**После (выходной `students_output.json`):**
[
  {
    "fio": "Смирнов Алексей Викторович",
    "birthdate": "2008-01-15",
    "group": "БИВТ-26-6-3",
    "gpa": 4.8
  }
]

## Скриншоты работы
<img width="764" height="211" alt="image" src="https://github.com/user-attachments/assets/5bf174dc-e6a5-41f3-a967-cdee2a36055d" />

<img width="778" height="327" alt="image" src="https://github.com/user-attachments/assets/6522b0c3-fbc0-40cc-863b-90ad867f00d8" />
