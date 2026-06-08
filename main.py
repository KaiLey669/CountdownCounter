def get_input_number():
    start_number = None
    try:
        start_number = int(input("Введите целое положительное число: "))
    except ValueError:
        print("Неверный ввод. Завершение работы программы.")

    return start_number


def start_countdown():
    number = get_input_number()
    if number is None:
        return

    if number >= 0:
        while number >= 0:
            print(number)
            number -= 1
    else:
        print("Введено некорректное число. Завершение работы программы.")


start_countdown()
