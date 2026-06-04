"""
Базовый Page Object с общими методами для всех страниц.
"""
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException, NoSuchElementException
from typing import Tuple


class BasePage:
    """
    Базовый класс для всех Page Objects.

    Содержит общие методы для работы с элементами страницы:
    - Поиск элементов
    - Клики
    - Ввод текста
    - Ожидание элементов
    - Получение текста и атрибутов
    """

    def __init__(self, driver):
        """
        Инициализация базовой страницы.

        Args:
            driver: Экземпляр WebDriver
        """
        self.driver = driver
        self.timeout = 10  # Таймаут ожидания элементов в секундах

    def open(self, url: str):
        """
        Открыть URL в браузере.

        Args:
            url: URL для открытия
        """
        self.driver.get(url)

    def find_element(self, locator: Tuple[str, str]):
        """
        Найти элемент на странице.

        Args:
            locator: Кортеж (стратегия поиска, значение локатора)
                    Например: (By.ID, "element_id")

        Returns:
            WebElement: Найденный элемент

        Raises:
            NoSuchElementException: Если элемент не найден
        """
        return self.driver.find_element(*locator)

    def find_elements(self, locator: Tuple[str, str]):
        """
        Найти все элементы по локатору.

        Args:
            locator: Кортеж (стратегия поиска, значение локатора)

        Returns:
            list: Список найденных WebElement
        """
        return self.driver.find_elements(*locator)

    def click(self, locator: Tuple[str, str]):
        """
        Кликнуть по элементу.

        Args:
            locator: Кортеж (стратегия поиска, значение локатора)
        """
        element = self.wait_for_element(locator)
        element.click()

    def input_text(self, locator: Tuple[str, str], text: str):
        """
        Ввести текст в поле ввода.

        Args:
            locator: Кортеж (стратегия поиска, значение локатора)
            text: Текст для ввода
        """
        element = self.wait_for_element(locator)
        element.clear()
        element.send_keys(text)

    def get_text(self, locator: Tuple[str, str]) -> str:
        """
        Получить текст элемента.

        Args:
            locator: Кортеж (стратегия поиска, значение локатора)

        Returns:
            str: Текст элемента
        """
        element = self.find_element(locator)
        return element.text

    def get_attribute(self, locator: Tuple[str, str], attribute: str) -> str:
        """
        Получить значение атрибута элемента.

        Args:
            locator: Кортеж (стратегия поиска, значение локатора)
            attribute: Название атрибута

        Returns:
            str: Значение атрибута
        """
        element = self.find_element(locator)
        return element.get_attribute(attribute)

    def is_element_displayed(self, locator: Tuple[str, str]) -> bool:
        """
        Проверить отображается ли элемент на странице.

        Args:
            locator: Кортеж (стратегия поиска, значение локатора)

        Returns:
            bool: True если элемент отображается, False иначе
        """
        try:
            element = self.find_element(locator)
            return element.is_displayed()
        except NoSuchElementException:
            return False

    def wait_for_element(self, locator: Tuple[str, str], timeout: int = None):
        """
        Ожидать появления элемента на странице.

        Args:
            locator: Кортеж (стратегия поиска, значение локатора)
            timeout: Время ожидания в секундах (опционально)

        Returns:
            WebElement: Найденный элемент

        Raises:
            TimeoutException: Если элемент не появился в течение timeout
        """
        timeout = timeout if timeout else self.timeout
        return WebDriverWait(self.driver, timeout).until(
            EC.presence_of_element_located(locator)
        )

    def wait_for_element_visible(self, locator: Tuple[str, str], timeout: int = None):
        """
        Ожидать что элемент станет видимым.

        Args:
            locator: Кортеж (стратегия поиска, значение локатора)
            timeout: Время ожидания в секундах (опционально)

        Returns:
            WebElement: Видимый элемент

        Raises:
            TimeoutException: Если элемент не стал видимым в течение timeout
        """
        timeout = timeout if timeout else self.timeout
        return WebDriverWait(self.driver, timeout).until(
            EC.visibility_of_element_located(locator)
        )

    def wait_for_element_clickable(self, locator: Tuple[str, str], timeout: int = None):
        """
        Ожидать что элемент станет кликабельным.

        Args:
            locator: Кортеж (стратегия поиска, значение локатора)
            timeout: Время ожидания в секундах (опционально)

        Returns:
            WebElement: Кликабельный элемент

        Raises:
            TimeoutException: Если элемент не стал кликабельным в течение timeout
        """
        timeout = timeout if timeout else self.timeout
        return WebDriverWait(self.driver, timeout).until(
            EC.element_to_be_clickable(locator)
        )

    def get_page_title(self) -> str:
        """
        Получить заголовок страницы (title).

        Returns:
            str: Заголовок страницы
        """
        return self.driver.title

    def get_current_url(self) -> str:
        """
        Получить текущий URL страницы.

        Returns:
            str: Текущий URL
        """
        return self.driver.current_url

    def scroll_to_element(self, locator: Tuple[str, str]):
        """
        Прокрутить страницу к элементу.

        Args:
            locator: Кортеж (стратегия поиска, значение локатора)
        """
        element = self.find_element(locator)
        self.driver.execute_script("arguments[0].scrollIntoView(true);", element)
