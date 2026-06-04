# Автотесты для smartranking.ru

**Проект UI-автотестов на Python + Selenium для сайта smartranking.ru**

Разработано для учебного курса "Основы тестирования ПО" (УлГУ, Волков М.А.)

---

## 📋 Описание проекта

Данный проект содержит набор автоматизированных UI-тестов для сайта [smartranking.ru](https://smartranking.ru) - рейтинга топ российских IT-компаний.

**Покрытие тестами:**
- ✅ **Основная функциональность (10 тест-кейсов)** - test_main_functionality.py
  - Загрузка главной страницы с метриками
  - Навигационное меню и доступность разделов
  - Таблица рейтинга BigTech 100
  - Корректность данных о компаниях
  - Переход на профили компаний
  - Выпадающие меню рейтингов
  - Раздел исследований
  - Раздел трендов
  - Форма подписки
  - Контактная информация в футере

**Всего тест-кейсов: 10**

---

## 🏗️ Архитектура проекта

Проект использует **Page Object Model (POM)** - паттерн проектирования автотестов, который:
- Разделяет логику тестов и работу с элементами страниц
- Упрощает поддержку тестов при изменении UI
- Делает код более читаемым и переиспользуемым

### Структура проекта

```
tests_smartranking/
├── pages/                      # Page Objects (модели страниц)
│   ├── __init__.py
│   ├── base_page.py           # Базовый класс для всех страниц
│   ├── main_page.py           # Главная страница smartranking.ru
│   └── company_page.py        # Страница отдельной компании
├── tests/                      # Тесты
│   ├── __init__.py
│   ├── test_mainfunctionality.py     # Тесты основной функциональности сайта (10 тест-кейсов)
├── conftest.py                # Конфигурация pytest (фикстуры)
├── requirements.txt           # Зависимости проекта
├── .gitignore                 # Игнорируемые файлы для Git
└── README.md                  # Документация (этот файл)
```

---

## 🚀 Установка и настройка

### Требования

- **Python 3.8+** (рекомендуется Python 3.14)
- **Google Chrome** (последняя версия)
- **pip** (менеджер пакетов Python)

### Шаг 1: Клонировать репозиторий

```bash
cd /Users/egor/tests_smartranking
```

### Шаг 2: Создать виртуальное окружение (рекомендуется)

```bash
python3 -m venv venv
source venv/bin/activate  # На macOS/Linux
# или
venv\Scripts\activate     # На Windows
```

### Шаг 3: Установить зависимости

```bash
pip install -r requirements.txt
```

Это установит:
- `selenium==4.18.1` - библиотека для управления браузером
- `webdriver-manager==4.0.1` - автоматическая загрузка драйвера Chrome
- `pytest==8.0.0` - фреймворк для запуска тестов
- `pytest-html==4.1.1` - генерация HTML-отчётов
- `pytest-xdist==3.5.0` - параллельный запуск тестов

---

## ▶️ Запуск тестов

### Запуск всех тестов

```bash
pytest -v
```

**Флаг `-v` (verbose)** - выводит подробную информацию о каждом тесте.

### Запуск конкретного файла с тестами

```bash
pytest tests/test_main_functionality.py -v
```

### Запуск конкретного тест-кейса

```bash
pytest tests/test_navigation.py::TestNavigation::test_home_page_opens_successfully -v
```

### Запуск с HTML-отчётом

```bash
pytest -v --html=report.html --self-contained-html
```

После выполнения откройте файл `report.html` в браузере для просмотра детального отчёта.

### Параллельный запуск тестов (быстрее)

```bash
pytest -v -n 4
```

**Флаг `-n 4`** - запускает 4 теста одновременно (ускоряет выполнение).

---

## 📝 Описание тест-кейсов

### Основная функциональность (`test_main_functionality.py`) - 10 тестов

1. **test_01_main_page_loads_with_key_metrics** - Главная страница загружается с ключевыми метриками (11 рейтингов, 3,200+ компаний)
2. **test_02_navigation_menu_all_sections_accessible** - Все разделы навигационного меню доступны (Рейтинги, Эфиры, Исследования, Тренды)
3. **test_03_bigtech100_ranking_table_displays** - Таблица рейтинга BigTech 100 отображается с данными о компаниях
4. **test_04_company_data_contains_required_fields** - Данные компаний содержат обязательные поля (название, рынок, метрики)
5. **test_05_company_profile_page_accessible** - Профиль компании доступен по клику, страница загружается
6. **test_06_rankings_dropdown_menu_works** - Выпадающее меню "Рейтинги" работает и содержит категории (Fintech, AI, Edtech и др.)
7. **test_07_research_section_contains_reports** - Раздел "Исследования" содержит отчёты с информацией
8. **test_08_trends_section_displays_analytics** - Раздел "Тренды" отображает аналитику с датами публикации
9. **test_09_newsletter_subscription_form_present** - Форма подписки на рассылку присутствует на странице
10. **test_10_page_footer_contains_contact_info** - Футер страницы содержит контактную информацию и копирайт

---

## 🔧 Конфигурация

### Headless режим

По умолчанию тесты запускаются в **headless режиме** (без открытия окна браузера).
Это настроено в `conftest.py`:

```python
chrome_options.add_argument("--headless")
```

Если нужно **видеть браузер** во время выполнения тестов (для отладки), закомментируйте эту строку.

### Таймауты

Неявное ожидание (implicit wait) установлено на **10 секунд**:

```python
driver.implicitly_wait(10)
```

Это означает что Selenium будет ждать появления элемента до 10 секунд перед тем как выбросить ошибку.

---

## 📊 Пример вывода тестов

```
tests/test_navigation.py::TestNavigation::test_home_page_opens_successfully PASSED [ 7%]
tests/test_navigation.py::TestNavigation::test_logo_is_displayed_and_clickable PASSED [14%]
tests/test_navigation.py::TestNavigation::test_navigation_menu_contains_required_items PASSED [21%]
tests/test_navigation.py::TestNavigation::test_search_field_is_present SKIPPED [28%]
tests/test_content.py::TestContent::test_companies_list_is_displayed PASSED [35%]
tests/test_content.py::TestContent::test_company_card_contains_required_info PASSED [42%]
tests/test_content.py::TestContent::test_company_page_navigation_works PASSED [50%]
tests/test_content.py::TestContent::test_company_page_has_required_blocks PASSED [57%]
tests/test_content.py::TestContent::test_ranking_table_has_correct_structure PASSED [64%]
tests/test_ui.py::TestUI::test_filters_or_sorting_displayed SKIPPED [71%]
tests/test_ui.py::TestUI::test_search_functionality_basic PASSED [78%]
tests/test_ui.py::TestUI::test_no_broken_images_on_main_page PASSED [85%]
tests/test_ui.py::TestUI::test_page_title_is_not_empty PASSED [100%]

====== 11 passed, 2 skipped in 45.2s ======
```

**SKIPPED** - тесты пропущены (например, если элемент не найден на странице, но это нормально).

---

## 🧪 Page Object Model

### BasePage

Базовый класс со стандартными методами:
- `find_element()` - найти элемент
- `click()` - кликнуть по элементу
- `input_text()` - ввести текст
- `get_text()` - получить текст элемента
- `is_element_displayed()` - проверить отображается ли элемент
- `wait_for_element()` - ждать появления элемента

### MainPage

Методы для работы с главной страницей:
- `open_main_page()` - открыть главную страницу
- `is_logo_displayed()` - проверить отображение логотипа
- `get_nav_menu_items()` - получить пункты меню
- `search()` - выполнить поиск
- `get_company_cards_count()` - получить количество компаний

### CompanyPage

Методы для работы со страницей компании:
- `get_company_name()` - получить название компании
- `is_company_description_displayed()` - проверить описание
- `has_required_company_info()` - проверить наличие обязательной информации

---

## 🛠️ Технологический стек

- **Python 3.14** - язык программирования
- **Selenium 4.18.1** - библиотека для автоматизации браузера
- **Pytest 8.0.0** - фреймворк для тестирования
- **WebDriver Manager 4.0.1** - автоматическое управление драйверами браузеров
- **Chrome WebDriver** - драйвер для Google Chrome (загружается автоматически)

---

## 📞 Контакты

**Автор:** Егор
**Учебное заведение:** УлГУ (Ульяновский государственный университет)
**Курс:** Основы тестирования ПО
**Преподаватель:** Волков М.А.
**Дата:** Июнь 2026

---

## 📚 Полезные ссылки

- [Документация Selenium](https://www.selenium.dev/documentation/)
- [Документация Pytest](https://docs.pytest.org/)
- [Page Object Model паттерн](https://selenium-python.readthedocs.io/page-objects.html)
- [Сайт для тестирования: smartranking.ru](https://smartranking.ru)

---

**Удачного тестирования! 🚀**
