if __name__ == "__main__":
    try:
        reference_year = int(input("Отчётный год: "))
    except ValueError:
        print("Ошибка: год должен быть целым числом")
        raise SystemExit(1)
    if not 1 <= reference_year <= 9999:
        print("Ошибка: год должен быть от 1 до 9999")
        raise SystemExit(1)

    workers = []
    print("Команды: add, list, select N, help, exit")
    while True:
        parts = input("Команда: ").strip().split()
        if not parts:
            continue
        command = parts[0].casefold()

        if command == "exit" and len(parts) == 1:
            break

        elif command == "add" and len(parts) == 1:
            name = input("Фамилия и инициалы: ").strip()
            post = input("Должность: ").strip()
            try:
                year = int(input("Год приёма: "))
            except ValueError:
                print("Ошибка: год должен быть целым числом")
                continue
            if not name or not post or not 1 <= year <= reference_year:
                print("Ошибка: заполните поля и проверьте год")
                continue
            
            worker = {"name": name, "post": post, "year": year}
            workers.append(worker)
            workers.sort(key=lambda item: item["name"].casefold())
            print("Запись добавлена")

        elif command == "list" and len(parts) == 1:
            if not workers:
                print("Список работников пуст")
                continue
            print(f"{'№':>3} | {'Фамилия и инициалы':<38} | {'Должность':<30} | Год")
            for number, worker in enumerate(workers, start=1):
                print(
                    f"{number:>3} | {worker['name']:<38} | "
                    f"{worker['post']:<30} | {worker['year']}"
                )

        elif command == "select" and len(parts) == 2:
            try:
                period = int(parts[1])
            except ValueError:
                print("Ошибка: стаж должен быть целым числом")
                continue
            if period < 0:
                print("Ошибка: стаж не может быть отрицательным")
                continue
            selected = [
                worker for worker in workers
                if reference_year - worker["year"] > period
            ]
            
            if not selected:
                print("Работники с таким стажем не найдены")
            else:
                for worker in selected:
                    experience = reference_year - worker["year"]
                    print(f"{worker['name']} ({experience})")

        elif command == "help" and len(parts) == 1:
            print("add - добавить работника")
            print("list - вывести записи по алфавиту")
            print("select N - стаж строго больше N")
            print("exit - завершить программу")

        else:
            print("Неизвестная команда или неверное число аргументов")