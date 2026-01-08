def input_number(prompt="Введіть число: "):
    while True:
        try:
            num = float(input(prompt))
            return num
        except ValueError:
            print("Це не число. Спробуйте ще раз.")

def calculator():
    print("\nКалькулятор")
    print("Оберіть операцію:")
    print("+ (додавання)")
    print("- (віднімання)")
    print("* (множення)")
    print("/ (ділення)")
    while True:
        op = input("Операція: ")
        if op not in ['+', '-', '*', '/']:
            print("Невірна операція. Спробуйте ще раз.")
            continue
        a = input_number("Перше число: ")
        b = input_number("Друге число: ")
        try:
            if op == '+':
                result = a + b
            elif op == '-':
                result = a - b
            elif op == '*':
                result = a * b
            elif op == '/':
                result = a / b
            print(f"Результат: {result}")
            break
        except ZeroDivisionError:
            print("Ділення на нуль! Спробуйте ще раз.")

def input_age():
    while True:
        try:
            age = int(input("Вік: "))
            if 1 <= age <= 120:
                print(f"Ваш вік: {age}")
                return age
            else:
                print("Вік має бути від 1 до 120.")
        except ValueError:
            print("Введіть коректне число.")

def list_index():
    numbers = [10, 20, 30, 40, 50]
    print(f"Список: {numbers}")
    try:
        idx = int(input("Введіть індекс (0-4): "))
        print(f"Число за індексом {idx}: {numbers[idx]}")
    except (ValueError, IndexError):
        print("Невірний індекс!")

def read_file():
    filename = input("Введіть ім'я файлу для читання: ")
    try:
        with open(filename, 'r', encoding='utf-8') as f:
            print(f.read())
    except FileNotFoundError:
        print("Файл не знайдено!")

def currency_converter():
    print("\nКонвертер валют (USD -> UAH)")
    USD_UAH = 40.0
    try:
        amount = float(input("Введіть суму в USD: "))
        if amount < 0:
            raise ValueError
        print(f"{amount} USD = {amount * USD_UAH} UAH")
    except ValueError:
        print("Введіть коректну суму!")

def my_program():
    print("\nМоя програма: Введіть два числа для ділення та збереження у файл")
    try:
        x = float(input("x: "))
        y = float(input("y: "))
        try:
            res = x / y
        except ZeroDivisionError:
            print("Ділення на нуль!")
            return
        filename = input("Введіть ім'я файлу для запису: ")
        try:
            with open(filename, 'w', encoding='utf-8') as f:
                f.write(f"Результат: {res}\n")
            print("Результат записано у файл.")
        except Exception as e:
            print(f"Помилка запису у файл: {e}")
    except ValueError:
        print("Введіть коректні числа!")

if __name__ == "__main__":
    print("1. Перевірка на число")
    input_number()
    print("\n2. Калькулятор")
    calculator()
    print("\n3. Валідація віку")
    input_age()
    print("\n4. Робота зі списком")
    list_index()
    print("\n5. Робота з файлом")
    read_file()
    print("\n6. Конвертер валют")
    currency_converter()
    print("\n7. Власна програма")
    my_program()