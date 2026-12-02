import unittest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options

from pages.simple_calculator_page import SimpleCalculatorPage


class TestSimpleCalculator(unittest.TestCase):
    """Тесты для Simple Calculator (Page Object Model)."""

    BASE_URL = "https://www.globalsqa.com/angularJs-protractor/SimpleCalculator/"

    def setUp(self):
        """Инициализация браузера перед каждым тестом."""
        chrome_options = Options()
        chrome_options.add_argument("--headless")          # безголовый режим (удобно для CI)
        chrome_options.add_argument("--no-sandbox")
        chrome_options.add_argument("--disable-dev-shm-usage")
        chrome_options.add_argument("--window-size=1280,800")

        self.driver = webdriver.Chrome(options=chrome_options)
        self.page = SimpleCalculatorPage(self.driver)
        self.page.open(self.BASE_URL)

    def tearDown(self):
        """Закрытие браузера после каждого теста."""
        if self.driver:
            self.driver.quit()

    # ---------- Вспомогательный метод ----------
    def calculate(self, a, b, operation):
        """Выполняет расчёт через Page Object и возвращает результат."""
        self.page.enter_first_number(a)
        self.page.enter_second_number(b)
        self.page.select_operation(operation)
        return self.page.get_result_value()

    # ---------- Тесты арифметических операций ----------
    def test_addition(self):
        """Проверка сложения: 15 + 27 = 42."""
        result = self.calculate(15, 27, '+')
        self.assertEqual(result, '42')

    def test_subtraction(self):
        """Проверка вычитания: 50 - 18 = 32."""
        result = self.calculate(50, 18, '-')
        self.assertEqual(result, '32')

    def test_multiplication(self):
        """Проверка умножения: 7 * 8 = 56."""
        result = self.calculate(7, 8, '*')
        self.assertEqual(result, '56')

    def test_division(self):
        """Проверка деления: 100 / 4 = 25."""
        result = self.calculate(100, 4, '/')
        self.assertEqual(result, '25')

    def test_division_resulting_in_fraction(self):
        """Проверка деления с дробным результатом: 10 / 4 = 2.5."""
        result = self.calculate(10, 4, '/')
        self.assertEqual(result, '2.5')

    # ---------- Граничные значения ----------
    def test_zero_plus_zero(self):
        """Граничный случай: 0 + 0 = 0."""
        result = self.calculate(0, 0, '+')
        self.assertEqual(result, '0')

    def test_negative_numbers(self):
        """Отрицательные числа: -5 + (-3) = -8."""
        result = self.calculate(-5, -3, '+')
        self.assertEqual(result, '-8')

    def test_large_numbers(self):
        """Большие числа: 999999 * 1000 = 999999000."""
        result = self.calculate(999999, 1000, '*')
        self.assertEqual(result, '999999000')

    def test_float_precision(self):
        """Проверка точности с плавающей точкой: 0.1 + 0.2 = 0.30000000000000004."""
        result = self.calculate(0.1, 0.2, '+')
        # JavaScript может выдать 0.30000000000000004
        self.assertIn(result, ['0.3', '0.30000000000000004'])

    # ---------- Обработка деления на ноль ----------
    def test_division_by_zero(self):
        """
        Деление на ноль: 10 / 0.
        В JavaScript результат — Infinity, что отображается в интерфейсе.
        """
        result = self.calculate(10, 0, '/')
        self.assertIn(result, ['Infinity', '∞'])

    def test_zero_divided_by_zero(self):
        """0 / 0 → NaN (Not a Number)."""
        result = self.calculate(0, 0, '/')
        self.assertEqual(result, 'NaN')

    # ---------- Тесты кнопок ±1 ----------
    def test_increment_button_a(self):
        """Кнопка '+1' для поля a увеличивает значение на 1."""
        self.page.enter_first_number(5)
        self.page.click_increment_a()
        self.assertEqual(self.page.get_current_a_value(), '6')

    def test_decrement_button_a(self):
        """Кнопка '-1' для поля a уменьшает значение на 1."""
        self.page.enter_first_number(5)
        self.page.click_decrement_a()
        self.assertEqual(self.page.get_current_a_value(), '4')

    def test_increment_button_b(self):
        """Кнопка '+1' для поля b увеличивает значение на 1."""
        self.page.enter_second_number(10)
        self.page.click_increment_b()
        self.assertEqual(self.page.get_current_b_value(), '11')

    def test_decrement_button_b(self):
        """Кнопка '-1' для поля b уменьшает значение на 1."""
        self.page.enter_second_number(10)
        self.page.click_decrement_b()
        self.assertEqual(self.page.get_current_b_value(), '9')


if __name__ == '__main__':
    unittest.main(verbosity=2)