import logging
import time
from functools import lru_cache
#настройка логгера
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s"
)
logger = logging.getLogger(__name__)
#фибаначи - интеративная реализация (через цикл)
def fib_iter(n: int) -> int:
    a, b = 0, 1
    for _ in range(n):
        a, b = b, a + b
    return a
#фибаначчи - рекурсивная реализация с мемоизацией
@lru_cache(maxsize=None)
def fib_rec(n: int) -> int:
    if n < 2:
        return n
    return fib_rec(n - 1) + fib_rec(n - 2)
#функция замера времени
def measure_time(func, n: int, name: str):
    start = time.perf_counter()
    result = func(n)
    end = time.perf_counter()
    logger.info(
        f"{name}: fib({n}) = {result}, "
        f"за время = {(end - start):.6f} сек"
    )
#рекурсивный подсчет суммы в списке
def recursive_sum(data) -> int:
    total = 0
    for item in data:
        if isinstance(item, list):
            total += recursive_sum(item)
        else:
            total += item
    return total
# заруск
if __name__ == "__main__":
    N = 50
    logger.info("подсчет числа Фибоначчи")
    measure_time(fib_iter, N, "итеративная функция")
    measure_time(fib_rec, N, "рекурсивная функция")
    logger.info("подсчет суммы вложенного списка")
    example_list = [1, [2, 3], [4, [5, 6]], [-1, -5], 0]
    result = recursive_sum(example_list)
    logger.info(f"сумма элементов списка {example_list} = {result}")
    #trf
