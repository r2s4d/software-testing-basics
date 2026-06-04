"""
Page Object для главной страницы smartranking.ru
"""
from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class MainPage(BasePage):
    """
    Page Object для главной страницы smartranking.ru.

    Содержит локаторы и методы для взаимодействия с элементами главной страницы:
    - Навигационное меню
    - Логотип
    - Карточки компаний
    - Поиск
    - Метрики
    """

    # URL главной страницы
    URL = "https://smartranking.ru"

    # Локаторы элементов главной страницы
    LOGO = (By.CSS_SELECTOR, "a[href='/']")  # Логотип
    PAGE_TITLE = (By.TAG_NAME, "h1")  # Заголовок страницы

    # Навигационное меню
    NAV_MENU = (By.CSS_SELECTOR, "nav")
    NAV_MENU_ITEM_RATINGS = (By.XPATH, "//nav//a[contains(text(), 'Рейтинги')]")
    NAV_MENU_ITEM_BROADCASTS = (By.XPATH, "//nav//a[contains(text(), 'Эфиры')]")
    NAV_MENU_ITEM_RESEARCH = (By.XPATH, "//nav//a[contains(text(), 'Исследования')]")
    NAV_MENU_ITEM_TRENDS = (By.XPATH, "//nav//a[contains(text(), 'Тренды')]")
    NAV_MENU_ITEM_ABOUT = (By.XPATH, "//nav//a[contains(text(), 'О компании')]")

    # Поиск
    SEARCH_INPUT = (By.CSS_SELECTOR, "input[type='search'], input[placeholder*='Поиск']")
    SEARCH_BUTTON = (By.CSS_SELECTOR, "button[type='submit']")

    # Карточки компаний
    COMPANY_CARDS = (By.CSS_SELECTOR, ".company-card, [class*='company'], tr[class*='ranking']")
    COMPANY_CARD_NAME = (By.CSS_SELECTOR, ".company-name, [class*='company-name'], td a")
    COMPANY_CARD_POSITION = (By.CSS_SELECTOR, ".position, [class*='position'], td:first-child")

    # Метрики на главной странице
    METRICS_SECTION = (By.CSS_SELECTOR, "[class*='metrics'], [class*='stats']")
    METRIC_RANKINGS = (By.XPATH, "//*[contains(text(), 'рейтинг')]")
    METRIC_COMPANIES = (By.XPATH, "//*[contains(text(), 'компани')]")

    # Таблица рейтинга
    RANKING_TABLE = (By.CSS_SELECTOR, "table")
    RANKING_TABLE_ROWS = (By.CSS_SELECTOR, "table tbody tr")

    # Фильтры и сортировка
    FILTERS_SECTION = (By.CSS_SELECTOR, "[class*='filter'], [class*='sort']")

    def __init__(self, driver):
        """
        Инициализация главной страницы.

        Args:
            driver: Экземпляр WebDriver
        """
        super().__init__(driver)

    def open_main_page(self):
        """Открыть главную страницу smartranking.ru"""
        self.open(self.URL)

    def is_logo_displayed(self) -> bool:
        """
        Проверить отображается ли логотип.

        Returns:
            bool: True если логотип отображается
        """
        return self.is_element_displayed(self.LOGO)

    def click_logo(self):
        """Кликнуть по логотипу"""
        self.click(self.LOGO)

    def is_nav_menu_displayed(self) -> bool:
        """
        Проверить отображается ли навигационное меню.

        Returns:
            bool: True если меню отображается
        """
        return self.is_element_displayed(self.NAV_MENU)

    def get_nav_menu_items(self) -> list:
        """
        Получить список пунктов навигационного меню.

        Returns:
            list: Список текстов пунктов меню
        """
        menu_locators = [
            self.NAV_MENU_ITEM_RATINGS,
            self.NAV_MENU_ITEM_BROADCASTS,
            self.NAV_MENU_ITEM_RESEARCH,
            self.NAV_MENU_ITEM_TRENDS,
            self.NAV_MENU_ITEM_ABOUT
        ]
        items = []
        for locator in menu_locators:
            try:
                if self.is_element_displayed(locator):
                    items.append(self.get_text(locator))
            except:
                pass
        return items

    def is_search_displayed(self) -> bool:
        """
        Проверить отображается ли поле поиска.

        Returns:
            bool: True если поле поиска отображается
        """
        return self.is_element_displayed(self.SEARCH_INPUT)

    def search(self, query: str):
        """
        Выполнить поиск.

        Args:
            query: Поисковый запрос
        """
        self.input_text(self.SEARCH_INPUT, query)
        try:
            self.click(self.SEARCH_BUTTON)
        except:
            # Если нет кнопки поиска, нажимаем Enter
            from selenium.webdriver.common.keys import Keys
            search_field = self.find_element(self.SEARCH_INPUT)
            search_field.send_keys(Keys.RETURN)

    def get_company_cards_count(self) -> int:
        """
        Получить количество карточек компаний на странице.

        Returns:
            int: Количество карточек
        """
        cards = self.find_elements(self.COMPANY_CARDS)
        return len(cards)

    def get_ranking_table_rows_count(self) -> int:
        """
        Получить количество строк в таблице рейтинга.

        Returns:
            int: Количество строк
        """
        rows = self.find_elements(self.RANKING_TABLE_ROWS)
        return len(rows)

    def is_ranking_table_displayed(self) -> bool:
        """
        Проверить отображается ли таблица рейтинга.

        Returns:
            bool: True если таблица отображается
        """
        return self.is_element_displayed(self.RANKING_TABLE)

    def get_first_company_name(self) -> str:
        """
        Получить название первой компании в списке.

        Returns:
            str: Название компании
        """
        return self.get_text(self.COMPANY_CARD_NAME)

    def click_first_company(self):
        """Кликнуть по первой компании в списке"""
        self.click(self.COMPANY_CARD_NAME)

    def are_filters_displayed(self) -> bool:
        """
        Проверить отображаются ли фильтры.

        Returns:
            bool: True если фильтры отображаются
        """
        try:
            return self.is_element_displayed(self.FILTERS_SECTION)
        except:
            return False

    def is_metrics_section_displayed(self) -> bool:
        """
        Проверить отображается ли секция с метриками.

        Returns:
            bool: True если секция с метриками отображается
        """
        try:
            return self.is_element_displayed(self.METRICS_SECTION)
        except:
            return False
