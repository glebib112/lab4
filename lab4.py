import string
import time
from functools import reduce, wraps
from typing import Iterable


def log_calls(func):
    @wraps(func)
    def inner(*args, **kwargs):
        parts = [repr(a) for a in args] + [f"{k}={v!r}" for k, v in kwargs.items()]
        print(f"→ {func.__name__}({', '.join(parts)})")
        result = func(*args, **kwargs)
        print(f"← {func.__name__} = {result}")
        return result
    return inner


@log_calls
def add(a: int, b: int) -> int:
    return a + b


def timeit(func):
    @wraps(func)
    def inner(*args, **kwargs):
        start = time.perf_counter()
        result = func(*args, **kwargs)
        ms = (time.perf_counter() - start) * 1000
        print(f"{func.__name__} took ~{ms:.0f} ms")
        return result
    return inner


@timeit
def slow(n: int) -> int:
    time.sleep(0.05)
    return n * n


def is_strong_password(s: str) -> bool:
    return all([
        len(s) >= 8,
        any(c.isupper() for c in s),
        any(c.islower() for c in s),
        any(c.isdigit() for c in s),
        any(c in string.punctuation for c in s),
    ])


def all_close(xs: Iterable[float], tol: float = 1e-6) -> bool:
    xs = list(xs)
    if not xs:
        return True
    first = xs[0]
    return all(abs(x - first) <= tol for x in xs)


def has_prime(nums: Iterable[int]) -> bool:
    is_prime = lambda n: n > 1 and all(n % d != 0 for d in range(2, int(n ** 0.5) + 1))
    return any(is_prime(n) for n in nums)


def scale_and_shift(xs: Iterable[float], scale: float, shift: float) -> list[float]:
    return list(map(lambda x: scale * x + shift, xs))


def filter_emails(items: Iterable[str]) -> list[str]:
    return list(filter(lambda s: "@" in s and "." in s.split("@", 1)[1], items))


def char_hist(s: str) -> dict[str, int]:
    return reduce(lambda acc, ch: {**acc, ch: acc.get(ch, 0) + 1}, s, {})


def top_k(students: list[dict[str, int | str]], k: int) -> list[str]:
    ordered = sorted(students, key=lambda st: (-st["score"], st["name"]))
    return [st["name"] for st in ordered[:k]]


def minmax_scale(xs: list[float]) -> list[float]:
    if not xs:
        return []
    lo, hi = min(xs), max(xs)
    if lo == hi:
        return [0.0] * len(xs)
    return list(map(lambda x: (x - lo) / (hi - lo), xs))


if __name__ == "__main__":
    print("1. log_calls")
    print(add(2, 3))

    print("2. timeit")
    print(slow(10))

    print("3. is_strong_password")
    print(is_strong_password("Qwerty12!"))
    print(is_strong_password("qwerty12"))

    print("4. all_close")
    print(all_close([1.0, 1.0000005, 0.9999999], tol=1e-5))
    print(all_close([1.0, 1.1], tol=1e-3))

    print("5. has_prime")
    print(has_prime([4, 6, 8, 9]))
    print(has_prime([4, 6, 7, 9, 10]))

    print("6. scale_and_shift")
    print(scale_and_shift([1, 2, 3], 2.0, -1.0))

    print("7. filter_emails")
    print(filter_emails(["a@b.com", "wrong@", "x@y", "john.doe@mail.org"]))

    print("8. char_hist")
    print(char_hist("aba c"))

    print("9. top_k")
    students = [{"name": "Ann", "score": 90}, {"name": "Bob", "score": 95}, {"name": "Ada", "score": 95}]
    print(top_k(students, 2))

    print("10. minmax_scale")
    print(minmax_scale([10, 20, 30]))
    print(minmax_scale([5, 5, 5]))
