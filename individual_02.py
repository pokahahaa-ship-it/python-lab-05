if __name__ == "__main__":
    while True:
        try:
            n = int(input("Введите количество записей (n): "))
            if n < 0:
                print("Ошибка: количество не может быть отрицательным.")
                continue
            break
        except ValueError:
            print("Ошибка: введите целое число.")
            
    if n == 0:
        print("Словарь пуст")
        print("Нет данных")
    else:
        sections = {}
        print("Введите названия разделов (по одному на строку):")
        for _ in range(n):
            sec = input().strip().casefold()
            if not sec:
                print("Ошибка: пустая строка. Запись пропущена.")
                continue
            sections[sec] = sections.get(sec, 0) + 1
            
        print("\nНакопленный словарь (отсортированный):")
        for k_sec in sorted(sections.keys()):
            print(f"{k_sec}: {sections[k_sec]}")
            
        while True:
            try:
                k = int(input("\nВведите k (минимальное число просмотров): "))
                if k < 0:
                    print("Ошибка: k не может быть отрицательным.")
                    continue
                break
            except ValueError:
                print("Ошибка: введите целое число.")
                
        filtered = {sec: count for sec, count in sections.items() if count >= k}
        
        print(f"\nРазделы с числом просмотров не менее {k}:")
        if not filtered:
            print("Нет подходящих разделов.")
            print("Нет данных для среднего значения.")
        else:
            for sec, count in sorted(filtered.items()):
                print(f"{sec}: {count}")
                
            avg = sum(filtered.values()) / len(filtered)
            print(f"\nСреднее число просмотров на представленный раздел: {avg:.2f}")