if __name__ == "__main__":
    try:
        n = int(input("Введите количество пар: "))
        if n < 0:
            print("Ошибка: неверное количество.")
            raise SystemExit(1)
    except ValueError:
        print("Ошибка: введите целое число.")
        raise SystemExit(1)

    original_dict = {}
    
    for _ in range(n):
        k = input("Ключ: ").strip()
        v = input("Значение: ").strip()
        if k and v:
            original_dict[k] = v
        else:
            print("Ошибка: ключ и значение не могут быть пустыми.")
            
    inverted_dict = {}
    
    # Используем items() как требовалось
    for k, v in original_dict.items():
        if v in inverted_dict:
            # Если значение уже встречалось, делаем список
            if isinstance(inverted_dict[v], list):
                inverted_dict[v].append(k)
            else:
                # Если там была строка, превращаем в список из двух элементов
                inverted_dict[v] = [inverted_dict[v], k]
        else:
            # Если значения еще нет, просто записываем ключ
            inverted_dict[v] = k
            
    print(f"\nОбратный словарь: {inverted_dict}")