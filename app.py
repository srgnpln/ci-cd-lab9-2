"""
Простое приложение-калькулятор для тестирования
"""
def add(a, b):
    """Сложение"""
    return a + b

def subtract(a, b):
    """Вычитание"""
    return a - b

def multiply(a, b):
    """Умножение"""
    return a * b

def divide(a, b):
    """Деление"""
    if b == 0:
        raise ValueError("Cannot divide by zero")
    return a / b

def is_even(number):
    """Проверка на четность"""
    return number % 2 == 0

def main():
    """Главная функция"""
    print("Simple Calculator")
    print("=================")
    
    # Тестовые вызовы
    print(f"2 + 3 = {add(2, 3)}")
    print(f"5 - 2 = {subtract(5, 2)}")
    print(f"4 * 3 = {multiply(4, 3)}")
    print(f"10 / 2 = {divide(10, 2)}")
    print(f"Is 4 even? {is_even(4)}")
    print(f"Is 5 even? {is_even(5)}")

if __name__ == "__main__":
    main()