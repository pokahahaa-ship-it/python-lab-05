from string import ascii_lowercase

def calculate(a, b, c, d, universe):
    x = (a & c) | b
    not_a = universe - a
    not_b = universe - b
    y = (not_a & not_b) - (c | d)
    return sorted(x), sorted(y)

if __name__ == "__main__":
    U = set(ascii_lowercase)

    print("--- Тест 1: Все пусты ---")
    print(calculate(set(), set(), set(), set(), U))
    # Ожидание: X: [], Y: ['a', 'b', 'c' ... 'z']

    print("\n--- Тест 2: Все совпадают ({a, b}) ---")
    a = b = c = d = set("ab")
    print(calculate(a, b, c, d, U))
    # Ожидание: X: ['a', 'b'], Y: все буквы кроме a, b

    print("\n--- Тест 3: Не пересекаются ({a}, {b}, {c}, {d}) ---")
    a, b, c, d = set("a"), set("b"), set("c"), set("d")
    print(calculate(a, b, c, d, U))
    # Ожидание: X: ['b'], Y: все буквы кроме a, b, c, d

    print("\n--- Тест 4: C включено в A (A={a,b}, C={a}, B={c}, D={d}) ---")
    a, b, c, d = set("ab"), set("c"), set("a"), set("d")
    print(calculate(a, b, c, d, U))
    # Ожидание: X: ['a', 'c'], Y: все буквы кроме a, b, c, d