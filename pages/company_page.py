"""
Page Object для страницы компании smartranking.ru
"""
from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class CompanyPage(BasePage):
    """
    Page Object для страницы отдельной компании на smartranking.ru.

    Содержит локаторы и методы для взаимодействия с элементами страницы компании:
    - Название компании
    - Описание компании
    - CEO
    - Метрики (выручка, рост)
    - Рыночный сегмент
    """

    # Локаторы элементов страницы компании
    COMPANY_NAME = (By.CSS_SELECTOR, "h1, [class*='company-name'], [class*='title']")
    COMPANY_DESCRIPTION = (By.CSS_SELECTOR, "[class*='description'], [class*='about'], p")
    COMPANY_CEO = (By.XPATH, "//*[contains(text(), 'CEO') or contains(text(), 'Генеральный директор')]")
    COMPANY_REVENUE = (By.XPATH, "//*[contains(text(), 'Выручка') or contains(text(), 'млрд')]")
    COMPANY_GROWTH = (By.XPATH, "//*[contains(text(), 'Рост') or contains(text(), '%')]")
    COMPANY_MARKET = (By.XPATH, "//*[contains(text(), 'Рынок') or contains(text(), 'Сегмент')]")
    COMPANY_POSITION = (By.XPATH, "//*[contains(text(), 'Место') or contains(text(), 'Позиция') or contains(text(), '№')]")

    # Секции на странице компании
    ABOUT_SECTION = (By.CSS_SELECTOR, "[class*='about'], section")
    METRICS_SECTION = (By.CSS_SELECTOR, "[class*='metrics'], [class*='stats']")
    CONTACT_SECTION = (By.CSS_SELECTOR, "[class*='contact']")

    # Навигация
    BACK_BUTTON = (By.XPATH, "//a[contains(text(), 'Назад')]")
    BREADCRUMBS = (By.CSS_SELECTOR, "[class*='breadcrumb']")

    def __init__(self, driver):
        """
        Инициализация страницы компании.

        Args:
            driver: Экземпляр WebDriver
        """
        super().__init__(driver)

    def get_company_name(self) -> str:
        """
        Получить название компании.

        Returns:
            str: Название компании
        """
        return self.get_text(self.COMPANY_NAME)

    def is_company_name_displayed(self) -> bool:
        """
        Проверить отображается ли название компании.

        Returns:
            bool: True если название отображается
        """
        return self.is_element_displayed(self.COMPANY_NAME)

    def get_company_description(self) -> str:
        """
        Получить описание компании.

        Returns:
            str: Описание компании
        """
        try:
            return self.get_text(self.COMPANY_DESCRIPTION)
        except:
            return ""

    def is_company_description_displayed(self) -> bool:
        """
        Проверить отображается ли описание компании.

        Returns:
            bool: True если описание отображается
        """
        return self.is_element_displayed(self.COMPANY_DESCRIPTION)

    def is_ceo_info_displayed(self) -> bool:
        """
        Проверить отображается ли информация о CEO.

        Returns:
            bool: True если информация о CEO отображается
        """
        try:
            return self.is_element_displayed(self.COMPANY_CEO)
        except:
            return False

    def is_revenue_displayed(self) -> bool:
        """
        Проверить отображается ли информация о выручке.

        Returns:
            bool: True если информация о выручке отображается
        """
        try:
            return self.is_element_displayed(self.COMPANY_REVENUE)
        except:
            return False

    def is_growth_displayed(self) -> bool:
        """
        Проверить отображается ли информация о росте.

        Returns:
            bool: True если информация о росте отображается
        """
        try:
            return self.is_element_displayed(self.COMPANY_GROWTH)
        except:
            return False

    def is_market_info_displayed(self) -> bool:
        """
        Проверить отображается ли информация о рынке.

        Returns:
            bool: True если информация о рынке отображается
        """
        try:
            return self.is_element_displayed(self.COMPANY_MARKET)
        except:
            return False

    def is_about_section_displayed(self) -> bool:
        """
        Проверить отображается ли секция "О компании".

        Returns:
            bool: True если секция отображается
        """
        try:
            return self.is_element_displayed(self.ABOUT_SECTION)
        except:
            return False

    def is_metrics_section_displayed(self) -> bool:
        """
        Проверить отображается ли секция с метриками.

        Returns:
            bool: True если секция отображается
        """
        try:
            return self.is_element_displayed(self.METRICS_SECTION)
        except:
            return False

    def has_required_company_info(self) -> bool:
        """
        Проверить что страница компании содержит основную информацию.
        Проверяет наличие хотя бы названия компании.

        Returns:
            bool: True если есть необходимая информация
        """
        return self.is_company_name_displayed()

    def is_breadcrumbs_displayed(self) -> bool:
        """
        Проверить отображаются ли хлебные крошки (breadcrumbs).

        Returns:
            bool: True если breadcrumbs отображаются
        """
        try:
            return self.is_element_displayed(self.BREADCRUMBS)
        except:
            return False

    def click_back(self):
        """Кликнуть по кнопке "Назад" """
        try:
            self.click(self.BACK_BUTTON)
        except:
            # Если кнопки "Назад" нет, используем браузерную навигацию
            self.driver.back()
