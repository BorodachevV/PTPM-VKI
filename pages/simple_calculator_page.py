from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class SimpleCalculatorPage:
    """Page Object для https://www.globalsqa.com/angularJs-protractor/SimpleCalculator/"""

    # ---------- Локаторы ----------
    _INPUT_A = (By.CSS_SELECTOR, "input[ng-model='a']")
    _INPUT_B = (By.CSS_SELECTOR, "input[ng-model='b']")
    _OPERATION_SELECT = (By.CSS_SELECTOR, "select[ng-model='operation']")
    _RESULT = (By.CSS_SELECTOR, "b.result")
    _BTN_INC_A = (By.XPATH, "//button[contains(text(), '+1')][1]")   # +1 для a
    _BTN_DEC_A = (By.XPATH, "//button[contains(text(), '-1')][1]")   # -1 для a
    _BTN_INC_B = (By.XPATH, "//button[contains(text(), '+1')][2]")   # +1 для b
    _BTN_DEC_B = (By.XPATH, "//button[contains(text(), '-1')][2]")   # -1 для b

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    # ---------- Вспомогательные методы ----------
    def _find(self, locator):
        """Ожидает появления элемента и возвращает его."""
        return self.wait.until(EC.presence_of_element_located(locator))

    def _click(self, locator):
        """Ожидает кликабельности и кликает."""
        element = self.wait.until(EC.element_to_be_clickable(locator))
        element.click()

    # ---------- Действия ----------
    def open(self, url="https://www.globalsqa.com/angularJs-protractor/SimpleCalculator/"):
        """Открывает страницу калькулятора."""
        self.driver.get(url)
        # Дожидаемся загрузки ключевого элемента
        self._find(self._RESULT)

    def enter_first_number(self, value):
        """Вводит число в поле 'a'."""
        field = self._find(self._INPUT_A)
        field.clear()
        field.send_keys(str(value))

    def enter_second_number(self, value):
        """Вводит число в поле 'b'."""
        field = self._find(self._INPUT_B)
        field.clear()
        field.send_keys(str(value))

    def select_operation(self, op):
        """
        Выбирает арифметическую операцию.
        Допустимые значения: '+', '-', '*', '/'.
        """
        select_element = Select(self._find(self._OPERATION_SELECT))
        select_element.select_by_value(op)

    def click_increment_a(self):
        """Нажимает кнопку '+1' для поля a."""
        self._click(self._BTN_INC_A)

    def click_decrement_a(self):
        """Нажимает кнопку '-1' для поля a."""
        self._click(self._BTN_DEC_A)

    def click_increment_b(self):
        """Нажимает кнопку '+1' для поля b."""
        self._click(self._BTN_INC_B)

    def click_decrement_b(self):
        """Нажимает кнопку '-1' для поля b."""
        self._click(self._BTN_DEC_B)

    # ---------- Получение состояния ----------
    def get_result_text(self):
        """Возвращает полный текст результата, например '5 + 3 = 8'."""
        return self._find(self._RESULT).text.strip()

    def get_result_value(self):
        """
        Извлекает числовое значение результата из строки вида 'a op b = result'.
        Возвращает строку (может быть 'Infinity', '-Infinity' или 'NaN').
        """
        full_text = self.get_result_text()
        # Ожидаемый формат: "число операция число = результат"
        # Берём всё после знака '='
        try:
            result_part = full_text.split('=')[-1].strip()
            return result_part
        except IndexError:
            return full_text

    def get_current_a_value(self):
        """Возвращает текущее значение поля a (для проверки кнопок ±1)."""
        return self._find(self._INPUT_A).get_attribute("value")

    def get_current_b_value(self):
        """Возвращает текущее значение поля b (для проверки кнопок ±1)."""
        return self._find(self._INPUT_B).get_attribute("value")