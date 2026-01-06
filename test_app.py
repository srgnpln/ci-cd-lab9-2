"""
Автотесты для приложения-калькулятора
"""
import pytest
from app import add, subtract, multiply, divide, is_even

class TestCalculator:
    """Тесты калькулятора"""
    
    def test_add(self):
        """Тест сложения"""
        assert add(2, 3) == 5
        assert add(-1, 1) == 0
        assert add(0, 0) == 0
        assert add(2.5, 3.5) == 6.0
    
    def test_subtract(self):
        """Тест вычитания"""
        assert subtract(5, 3) == 2
        assert subtract(0, 5) == -5
        assert subtract(10, 10) == 0
    
    def test_multiply(self):
        """Тест умножения"""
        assert multiply(3, 4) == 12
        assert multiply(0, 5) == 0
        assert multiply(-2, 3) == -6
        assert multiply(2.5, 4) == 10.0
    
    def test_divide(self):
        """Тест деления"""
        assert divide(10, 2) == 5
        assert divide(9, 3) == 3
        assert divide(5, 2) == 2.5
        
        # Тест деления на ноль
        with pytest.raises(ValueError, match="Cannot divide by zero"):
            divide(10, 0)
    
    def test_is_even(self):
        """Тест проверки четности"""
        assert is_even(2) == True
        assert is_even(0) == True
        assert is_even(3) == False
        assert is_even(-4) == True
        assert is_even(-5) == False

def test_integration():
    """Интеграционный тест"""
    # Последовательность операций
    result = add(10, 5)  # 15
    result = subtract(result, 3)  # 12
    result = multiply(result, 2)  # 24
    result = divide(result, 4)  # 6
    assert result == 6
    assert is_even(result) == True

# Для совместимости с простым запуском
def run_tests():
    """Запуск всех тестов"""
    import sys
    import os
    
    print("=" * 50)
    print("Running Automated Tests in CI/CD")
    print("=" * 50)
    
    # Запуск через pytest
    exit_code = pytest.main(["-v", __file__])
    
    if exit_code == 0:
        print("\n✅ All tests passed!")
    else:
        print("\n❌ Some tests failed!")
    
    return exit_code

if __name__ == "__main__":
    run_tests()