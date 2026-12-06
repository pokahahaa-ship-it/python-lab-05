from string import ascii_lowercase

if __name__ == "__main__":
    universe = set(ascii_lowercase)
    
    a = set("abhkor")
    b = set("bghls")
    c = set("klz")
    d = set("gjpquv")
    
    if not (a <= universe and b <= universe and c <= universe and d <= universe):
        print("Ошибка: одно из исходных множеств содержит элементы вне универсального множества!")
    else:
        x = (a & c) | b
        
        not_a = universe - a
        not_b = universe - b
        y = (not_a & not_b) - (c | d)
        
        print(f"X: {sorted(x)}")
        print(f"Y: {sorted(y)}")