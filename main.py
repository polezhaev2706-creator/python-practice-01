import argparse
import datetime
import sys


# --- ФУНКЦИЯ ДЛЯ ЗАПИСИ ОШИБОК В ЛОГ ---
def log_error(exception_type, error_msg, user_msg):
    """Записывает ошибку в errors.log"""
    now = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    with open("errors.log", "a", encoding="utf-8") as f:
        f.write(f"[{now}] {exception_type}:\n{error_msg}\nMessage: {user_msg}\n\n")


# --- ИНТЕРАКТИВНЫЙ РЕЖИМ (из ПР №1 и №2) ---
def interactive_mode():
    print("=== Консольный калькулятор (Интерактивный режим) ===")
    while True:
        try:
            a_str = input("Введите первое число: ").replace(',', '.')
            a = float(a_str)
            op = input("Введите операцию (+, -, *, /): ").strip()
            b_str = input("Введите второе число: ").replace(',', '.')
            b = float(b_str)

            if op not in ['+', '-', '*', '/']:
                raise ValueError(f"Неизвестная операция: {op}")

            if op == '/' and b == 0:
                raise ZeroDivisionError("Деление на ноль")

            if op == '+':
                res = a + b
            elif op == '-':
                res = a - b
            elif op == '*':
                res = a * b
            elif op == '/':
                res = a / b

            print(f"Результат: {res}")

        except ValueError as e:
            log_error("ValueError", str(e), "Ошибка при вводе числа или операции в интерактивном режиме.")
            print(f"Ошибка: {e}. Попробуйте снова.")
        except ZeroDivisionError as e:
            log_error("ZeroDivisionError", str(e), "Ошибка при делении на ноль в интерактивном режиме.")
            print("Ошибка: Деление на ноль невозможно.")
        except Exception as e:
            log_error(type(e).__name__, str(e), "Непредвиденная ошибка.")
            print(f"Ошибка: {e}")

        ans = input("Хотите выполнить ещё одну операцию? (да/нет): ").strip().lower()
        if ans not in ['да', 'нет']:
            print("Ошибка: введите 'да' или 'нет'.")
            continue
        if ans == 'нет':
            print("Работа программы завершена.")
            break


# --- РЕЖИМ КОМАНДНОЙ СТРОКИ (ПР №3) ---
def cli_mode():
    parser = argparse.ArgumentParser(description="Консольный калькулятор с аргументами командной строки.")

    # Позиционные аргументы
    parser.add_argument("num1", type=str, help="Первое число")
    parser.add_argument("num2", type=str, help="Второе число")

    # Именованные аргументы
    parser.add_argument("--operation", required=True, choices=['add', 'subtract', 'multiply', 'divide'],
                        help="Математическая операция: add, subtract, multiply, divide")
    parser.add_argument("--precision", type=int, default=None, help="Количество знаков после запятой")
    parser.add_argument("--verbose", action="store_true", help="Выводить подробную информацию")

    args = parser.parse_args()

    try:
        # Конвертация чисел с обработкой запятой
        try:
            a = float(args.num1.replace(',', '.'))
            b = float(args.num2.replace(',', '.'))
        except ValueError:
            raise ValueError("Некорректный ввод чисел.")

        # Выполнение операции
        if args.operation == 'add':
            res = a + b
        elif args.operation == 'subtract':
            res = a - b
        elif args.operation == 'multiply':
            res = a * b
        elif args.operation == 'divide':
            if b == 0:
                raise ZeroDivisionError("Деление на ноль.")
            res = a / b

        # Округление
        if args.precision is not None:
            res = round(res, args.precision)

        # Вывод результата
        if args.verbose:
            print(f"First number: {a}")
            print(f"Second number: {b}")
            print(f"Operation: {args.operation}")
            print(f"Result: {res}")
        else:
            print(f"Result: {res}")

    except ZeroDivisionError as e:
        log_error("ZeroDivisionError", str(e), "Ошибка при выполнении деления через CLI.")
        print(f"Ошибка: {e}")
        sys.exit(1)
    except ValueError as e:
        log_error("ValueError", str(e), "Ошибка при конвертации чисел через CLI.")
        print(f"Ошибка: {e}")
        sys.exit(1)
    except Exception as e:
        log_error(type(e).__name__, str(e), "Непредвиденная ошибка в CLI.")
        print(f"Ошибка: {e}")
        sys.exit(1)


if __name__ == "__main__":
    # Если переданы аргументы командной строки — работаем через CLI
    if len(sys.argv) > 1:
        cli_mode()
    else:
        # Если аргументов нет — работаем в интерактивном режиме (цикл)
        interactive_mode()