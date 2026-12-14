import timeit
from collections import deque
from pathlib import Path
import sys

# Подключаем корень проекта, чтобы импортировать write_csv из ЛР4
sys.path.insert(0, str(Path(__file__).parent.parent.parent))

from src.lab04.io_txt_csv import write_csv
from src.lab10.linked_list import ll_prepend


def bench_queue(n: int) -> tuple[float, float]:
    """Сравнивает n операций pop(0) у list и popleft() у deque."""
    lst = list(range(n))
    dq = deque(range(n))
    
    t_list = timeit.timeit(lambda: lst.pop(0), number=n)
    t_deque = timeit.timeit(lambda: dq.popleft(), number=n)
    
    return t_list, t_deque


def bench_prepend(n: int) -> tuple[float, float]:
    """Сравнивает n вставок в начало list.insert(0) и ll_prepend."""
    lst = list(range(n))
    head = None
    
    t_list = timeit.timeit(lambda: lst.insert(0, 0), number=n)
    
    # Для связного списка нужно обновлять head внутри цикла.
    # Обернем в функцию, чтобы замерить честно.
    def do_ll():
        nonlocal head
        for _ in range(n):
            head = ll_prepend(head, 0)
            
    t_ll = timeit.timeit(do_ll, number=1)
    return t_list, t_ll


def main():
    rows = []
    header = ("operation", "n", "list_time", "alt_time", "ratio")

    for n in [10_000, 100_000]:
        # 1. Очередь
        t_list, t_deque = bench_queue(n)
        ratio = t_list / t_deque if t_deque > 0 else 0
        print(f"QUEUE pop(0) vs popleft | n={n}: list={t_list:.4f}s, deque={t_deque:.4f}s, в {ratio:.1f} раз быстрее")
        rows.append(("queue", n, f"{t_list:.6f}", f"{t_deque:.6f}", f"{ratio:.2f}"))

        # 2. Вставка в начало
        t_list, t_ll = bench_prepend(n)
        ratio = t_list / t_ll if t_ll > 0 else 0
        print(f"PREPEND list.insert(0) vs ll_prepend | n={n}: list={t_list:.4f}s, ll={t_ll:.4f}s, в {ratio:.1f} раз быстрее")
        rows.append(("prepend", n, f"{t_list:.6f}", f"{t_ll:.6f}", f"{ratio:.2f}"))

    # Сохраняем в CSV
    out_path = "data/lab10/bench.csv"
    Path(out_path).parent.mkdir(parents=True, exist_ok=True)
    write_csv(rows, out_path, header=header)
    print(f"\nРезультаты сохранены в {out_path}")


if __name__ == "__main__":
    main()