import random
import time


def make_data():
    random.seed(42)
    a = [random.randint(0, 9999) for _ in range(5000)]

    d = {
        "A_random": a,
        "B_sorted": sorted(a),
        "C_reverse": sorted(a, reverse=True),
        "E_dups": [random.randint(0, 49) for _ in range(5000)]
    }

    b = sorted(a)
    for _ in range(50):
        i = random.randint(0, len(b) - 2)
        b[i], b[i + 1] = b[i + 1], b[i]
    d["D_nearly"] = b

    return d


def bubble(a):
    a = a.copy()
    c = s = 0

    for i in range(len(a) - 1):
        for j in range(len(a) - i - 1):
            c += 1
            if a[j] > a[j + 1]:
                a[j], a[j + 1] = a[j + 1], a[j]
                s += 1

    return a, c, s


def early(a):
    a = a.copy()
    c = s = 0

    for i in range(len(a) - 1):
        changed = False
        for j in range(len(a) - i - 1):
            c += 1
            if a[j] > a[j + 1]:
                a[j], a[j + 1] = a[j + 1], a[j]
                s += 1
                changed = True
        if not changed:
            break

    return a, c, s


def last_swap(a):
    a = a.copy()
    c = s = 0
    end = len(a) - 1

    while end > 0:
        last = 0
        for j in range(end):
            c += 1
            if a[j] > a[j + 1]:
                a[j], a[j + 1] = a[j + 1], a[j]
                s += 1
                last = j
        end = last

    return a, c, s


def run(a, func):
    start = time.perf_counter()
    res, c, s = func(a)
    t = time.perf_counter() - start
    return res, c, s, t


def main():
    data = make_data()
    funcs = {
        "Пузырьковая": bubble,
        "Ранний выход": early,
        "Последний обмен": last_swap
    }

    print("Автор: Виола")
    print("\nПроверка:")
    for name, a in data.items():
        ok = all(run(a, f)[0] == sorted(a) for f in funcs.values())
        print(name, "-", "верно" if ok else "ошибка")

    print("\nРезультаты:")
    print("Набор | Метод | Сравнения | Обмены | Время")
    for name, a in data.items():
        for title, f in funcs.items():
            _, c, s, t = run(a, f)
            print(f"{name} | {title} | {c} | {s} | {t:.6f}")

    n = len(data["A_random"])
    print("\nОжидаемые сравнения базовой сортировки:")
    print(n * (n - 1) // 2)


if __name__ == "__main__":
    main()
