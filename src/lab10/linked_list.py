from typing import Any


class Node:
    """Узел односвязного списка (единственный класс в семестре)."""
    def __init__(self, value: Any, next: "Node | None" = None):
        self.value = value
        self.next = next


def ll_from_list(values: list) -> Node | None:
    """Собирает связный список из обычного."""
    head = None
    # Идем с конца, чтобы каждый новый узел становился головой
    for v in reversed(values):
        head = Node(v, head)
    return head


def ll_to_list(head: Node | None) -> list:
    """Возвращает значения от головы к хвосту."""
    res = []
    cur = head
    while cur is not None:
        res.append(cur.value)
        cur = cur.next
    return res


def ll_length(head: Node | None) -> int:
    """Количество узлов."""
    count = 0
    cur = head
    while cur is not None:
        count += 1
        cur = cur.next
    return count


def ll_prepend(head: Node | None, value: Any) -> Node:
    """Добавляет элемент в начало за O(1). Возвращает новую голову."""
    return Node(value, head)


def ll_append(head: Node | None, value: Any) -> Node:
    """Добавляет элемент в конец. Возвращает голову."""
    new_node = Node(value)
    if head is None:
        return new_node
    
    cur = head
    while cur.next is not None:
        cur = cur.next
    cur.next = new_node
    return head


def ll_insert(head: Node | None, idx: int, value: Any) -> Node:
    """Вставляет элемент по индексу idx."""
    if idx < 0:
        raise IndexError("Индекс не может быть отрицательным")
    
    new_node = Node(value)
    if idx == 0:
        new_node.next = head
        return new_node
        
    cur = head
    for i in range(idx - 1):
        if cur is None:
            raise IndexError("Индекс за пределами списка")
        cur = cur.next
        
    if cur is None:
        raise IndexError("Индекс за пределами списка")
        
    new_node.next = cur.next
    cur.next = new_node
    return head


def ll_remove(head: Node | None, value: Any) -> Node | None:
    """Удаляет первое вхождение value. Если не найдено — ValueError."""
    if head is None:
        raise ValueError("Значение не найдено в пустом списке")
        
    if head.value == value:
        return head.next
        
    cur = head
    while cur.next is not None:
        if cur.next.value == value:
            cur.next = cur.next.next
            return head
        cur = cur.next
        
    raise ValueError(f"Значение {value} не найдено")


def ll_reverse(head: Node | None) -> Node | None:
    """Разворачивает список на месте (итеративно, 3 ссылки)."""
    prev = None
    cur = head
    while cur is not None:
        nxt = cur.next   # запоминаем следующий
        cur.next = prev  # разворачиваем ссылку
        prev = cur       # сдвигаем prev
        cur = nxt        # сдвигаем cur
    return prev


def ll_repr(head: Node | None) -> str:
    """Строковое представление: [1] -> [2] -> [3] -> None"""
    if head is None:
        return "None"
        
    parts = []
    cur = head
    while cur is not None:
        parts.append(f"[{cur.value}]")
        cur = cur.next
    parts.append("None")
    return " -> ".join(parts)