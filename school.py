if __name__ == "__main__":
    try:
        n = int(input("Введите количество классов: "))
        if n < 0:
            print("Ошибка: количество не может быть отрицательным.")
            raise SystemExit(1)
    except ValueError:
        print("Ошибка: введите целое число.")
        raise SystemExit(1)

    school = {}
    
    # Заполнение словаря
    for _ in range(n):
        while True:
            name = input("Название класса: ").strip()
            try:
                count = int(input("Количество учащихся: "))
                if not name or count < 0:
                    print("Ошибка: пустое имя или отрицательное число. Повторите ввод.")
                    continue
                school[name] = count
                break # Выходим из цикла while, если ввод успешен
            except ValueError:
                print("Ошибка: количество должно быть целым числом. Повторите ввод.")

    print("\n--- Выполнение операций ---")
    
    # 1. Изменить
    print("1. Изменение численности:")
    name = input("Класс: ").strip()
    try:
        count = int(input("Новое число: "))
        if name in school and count >= 0:
            school[name] = count
        else:
            print("Ошибка: класса не существует или неверное число.")
    except ValueError:
        print("Ошибка: неверный формат числа.")

    # 2. Добавить
    print("\n2. Добавление класса:")
    name = input("Класс: ").strip()
    try:
        count = int(input("Число: "))
        if name not in school and name and count >= 0:
            school[name] = count
        else:
            print("Ошибка: класс уже есть или неверные данные.")
    except ValueError:
        print("Ошибка: неверный формат числа.")

    # 3. Удалить
    print("\n3. Удаление класса:")
    name = input("Класс: ").strip()
    if name in school:
        del school[name]
    else:
        print("Ошибка: класса не существует.")

    # Итоговый вывод
    print(f"\nИтоговый словарь: {school}")
    print(f"Всего учеников: {sum(school.values())}")