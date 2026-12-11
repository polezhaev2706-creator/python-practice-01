def get_number(prompt):
    """Запрашивает число с проверкой корректности ввода."""
    while True:
        value = input(prompt)
        try:
            return float(value)
        except ValueError:
            print("Ошибка: введите корректное число.")


def get_operation():
    """Запрашивает операцию с проверкой."""
    while True:
        op = input("Введите операцию (+, -, *, /): ").strip()
        if op in ("+", "-", "*", "/"):
            return op
        print("Ошибка: неверная операция. Допустимо: +, -, *, /")



def calculate(a, op, b):
    """Выполняет операцию. Возвращает (результат, ошибка)."""
    if op == "+":
        return a + b, None
    if op == "-":
        return a - b, None
    if op == "*":
        return a * b, None
    if op == "/":
        if b == 0:
            return None, "Ошибка: деление на ноль невозможно."
        return a / b, None
    return None, "Ошибка: неизвестная операция."


def ask_continue():
    """Спрашивает, продолжать ли работу. Возвращает True/False."""
    while True:
        answer = input("Хотите выполнить ещё одну операцию? (да/нет): ").strip().lower()
        if answer == "да":
            return True
        if answer == "нет":
            return False
        print("Ошибка: введите 'да' или 'нет'.")


def main():
    print("=== Консольный калькулятор ===")
    while True:
        a = get_number("Введите первое число: ")
        op = get_operation()
        b = get_number("Введите второе число: ")

        result, error = calculate(a, op, b)
        if error:
            print(error)
        else:
            # Красивый вывод: целые числа без .0
            if result == int(result):
                print(f"Результат: {int(result)}")
            else:
                print(f"Результат: {result}")

        if not ask_continue():
            print("Работа программы завершена.")
            break


if __name__ == "__main__":
    main()