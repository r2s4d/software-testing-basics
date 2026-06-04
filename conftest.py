"""
Конфигурация pytest и фикстуры для автотестов smartranking.ru
"""
import pytest
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from webdriver_manager.chrome import ChromeDriverManager


@pytest.fixture(scope="function")
def driver():
    """
    Фикстура для инициализации Chrome WebDriver в headless режиме.

    Создаёт новый экземпляр драйвера для каждого теста и закрывает его после завершения.

    Yields:
        webdriver.Chrome: Экземпляр Chrome WebDriver
    """
    # Настройки Chrome
    chrome_options = Options()
    chrome_options.add_argument("--headless")  # Запуск без GUI
    chrome_options.add_argument("--no-sandbox")
    chrome_options.add_argument("--disable-dev-shm-usage")
    chrome_options.add_argument("--disable-gpu")
    chrome_options.add_argument("--window-size=1920,1080")
    chrome_options.add_argument("--disable-blink-features=AutomationControlled")
    chrome_options.add_experimental_option("excludeSwitches", ["enable-automation"])
    chrome_options.add_experimental_option('useAutomationExtension', False)

    # Инициализация драйвера с автоматической загрузкой chromedriver
    driver_path = ChromeDriverManager().install()

    # Фикс для macOS: если путь указывает на неправильный файл, исправляем
    if "THIRD_PARTY_NOTICES" in driver_path:
        import os
        driver_path = os.path.join(os.path.dirname(driver_path), "chromedriver")

    service = Service(driver_path)
    driver = webdriver.Chrome(service=service, options=chrome_options)

    # Неявное ожидание (implicit wait) для всех элементов
    driver.implicitly_wait(10)

    yield driver

    # Закрытие драйвера после теста
    driver.quit()


@pytest.fixture(scope="function")
def base_url():
    """
    Фикстура с базовым URL сайта smartranking.ru

    Returns:
        str: Базовый URL для тестирования
    """
    return "https://smartranking.ru"
