if __name__ == "__main__":
    # Множество всех русских гласных
    vowels = set("аеёиоуыэюя")
    
    text = input("Введите строку: ").lower()
    
    count = 0
    found_vowels = set()
    
    # Проходимся по каждому символу, чтобы сохранить количество повторений
    for char in text:
        if char in vowels:
            count += 1
            found_vowels.add(char)
            
    print(f"Количество гласных: {count}")
    
    # Выводим отсортированный список уникальных гласных
    print(f"Различные гласные: {sorted(found_vowels)}")