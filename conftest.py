import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options as ChromeOptions
from selenium.webdriver.firefox.options import Options as FirefoxOptions


@pytest.fixture(params=['chrome', 'firefox'])
def driver(request):
    """Фикстура для разных браузеров"""
    driver = None
    
    if request.param == 'chrome':
        chrome_options = ChromeOptions()
        chrome_options.add_experimental_option("excludeSwitches", ["enable-logging"])
        driver = webdriver.Chrome(options=chrome_options)
        driver.implicitly_wait(10)
    elif request.param == 'firefox':
        firefox_options = FirefoxOptions()
        driver = webdriver.Firefox(options=firefox_options)
        driver.maximize_window()
        driver.implicitly_wait(10)

    yield driver
    
    if driver:
        driver.quit()

@pytest.fixture
def base_url():
    """Базовый URL приложения"""
    return "https://stellarburgers.education-services.ru/"