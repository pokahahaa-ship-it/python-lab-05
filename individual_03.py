if __name__ == "__main__":
    records = []
    
    # Правила: номер маршрута - строка не менее чем из 3 цифр (isascii + isdigit)
    def is_valid_route(r):
        return r.isascii() and r.isdigit() and len(r) >= 3

    print("Доступные команды: add, list, select ПУНКТ, help, exit")
    
    while True:
        try:
            user_input = input("\nКоманда: ").strip()
            if not user_input:
                continue
                
            parts = user_input.split(maxsplit=1)
            command = parts[0].casefold()
            
            if command == "exit" and len(parts) == 1:
                break
                
            elif command == "add" and len(parts) == 1:
                start = input("Начальный пункт (start): ").strip()
                finish = input("Конечный пункт (finish): ").strip()
                route = input("Номер маршрута (route): ").strip()
                
                if not start or not finish or not route:
                    print("Ошибка: все поля должны быть заполнены. Запись отклонена.")
                    continue
                    
                if not is_valid_route(route):
                    print("Ошибка: номер маршрута должен состоять минимум из 3 цифр. Запись отклонена.")
                    continue
                    
                record = {"start": start, "finish": finish, "route": route}
                records.append(record)
                # Сортировка по числовому значению
                records.sort(key=lambda item: int(item["route"]))
                print("Запись успешно добавлена.")
                
            elif command == "list" and len(parts) == 1:
                if not records:
                    print("Список записей пуст.")
                    continue
                    
                print(f"{'№':>3} | {'Начало':<20} | {'Конец':<20} | {'Маршрут':<10}")
                for i, rec in enumerate(records, 1):
                    print(f"{i:>3} | {rec['start']:<20} | {rec['finish']:<20} | {rec['route']:<10}")
                    
            elif command == "select" and len(parts) == 2:
                point = parts[1].strip().casefold()
                # Ищем совпадения в start или finish (без учета регистра)
                selected = [
                    rec for rec in records 
                    if rec["start"].casefold() == point or rec["finish"].casefold() == point
                ]
                
                if not selected:
                    print("Совпадений не найдено.")
                else:
                    for rec in selected:
                        print(f"{rec['start']} -> {rec['finish']} (Маршрут: {rec['route']})")
                        
            elif command == "help" and len(parts) == 1:
                print("add - добавить новую запись")
                print("list - вывести все записи")
                print("select ПУНКТ - найти маршруты по пункту отправления/назначения")
                print("exit - выход")
                
            else:
                print("Ошибка: неизвестная команда или неверный формат аргументов.")
                
        except Exception as e:
            print(f"Произошла непредвиденная ошибка: {e}")