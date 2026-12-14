from collections import deque
from typing import Any


# ================= СТЕК (LIFO) =================

def stack_push(st: list, item: Any) -> None:
    """Добавляет элемент на вершину стека."""
    st.append(item)


def stack_pop(st: list) -> Any:
    """Снимает и возвращает верхний элемент."""
    if not st:
        raise IndexError("Нельзя сделать pop из пустого стека")
    return st.pop()


def stack_peek(st: list) -> Any | None:
    """Возвращает верхний элемент без удаления (None, если стек пуст)."""
    if not st:
        return None
    return st[-1]


def stack_is_empty(st: list) -> bool:
    """True, если стек пуст."""
    return len(st) == 0


# ================= ОЧЕРЕДЬ (FIFO) =================

def queue_enqueue(q: deque, item: Any) -> None:
    """Добавляет элемент в конец очереди."""
    q.append(item)


def queue_dequeue(q: deque) -> Any:
    """Берет элемент из начала очереди и возвращает его."""
    if not q:
        raise IndexError("Нельзя сделать dequeue из пустой очереди")
    return q.popleft()


def queue_peek(q: deque) -> Any | None:
    """Возвращает первый элемент без удаления (None, если очередь пуста)."""
    if not q:
        return None
    return q[0]


def queue_is_empty(q: deque) -> bool:
    """True, если очередь пуста."""
    return len(q) == 0


# ================= ЗАДАЧА НА СТЕК =================

def is_balanced(s: str) -> bool:
    """Проверяет правильность скобочной последовательности ((), [], {})."""
    stack = []
    pairs = {")": "(", "]": "[", "}": "{"}
    
    for char in s:
        if char in "([{":
            stack.append(char)
        elif char in ")]}":
            if not stack or stack[-1] != pairs[char]:
                return False
            stack.pop()
            
    return len(stack) == 0