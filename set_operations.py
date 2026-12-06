from string import ascii_lowercase


if __name__ == "__main__":
    universe = set(ascii_lowercase)
    a = set("bcho")
    b = set("dfgovy")
    c = set("dejk")
    d = set("abfg")

    x = (a & b) | c
    not_b = universe - b
    not_c = universe - c
    y = (a - d) | (not_c - not_b)

    print(f"X: {', '.join(sorted(x))}")
    print(f"Y: {', '.join(sorted(y))}")