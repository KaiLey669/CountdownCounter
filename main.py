def get_input_number():
    try:
        start_number = int(input("Введите целое положительное число: "))
        if start_number >= 0:
            return start_number
        else:
            print("Введено некорректное число. Завершение работы программы.")
            return None
    except ValueError:
        print("Неверный ввод. Завершение работы программы.")
        return None

def start_countdown():
    number = get_input_number()
    if number is None:
        return

    while number >= 0:
        print(number)
        number -= 1


start_countdown()
