import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options as ChromeOptions
from selenium.webdriver.firefox.options import Options as FirefoxOptions


@pytest.fixture
def chrome_driver():
    """Фикстура для Chrome браузера"""
    chrome_options = ChromeOptions()
    chrome_options.add_experimental_option("excludeSwitches", ["enable-logging"])
    
    driver = webdriver.Chrome(options=chrome_options)
    driver.implicitly_wait(10)
    
    yield driver
    driver.quit()


@pytest.fixture
def firefox_driver():
    """Фикстура для Firefox браузера"""
    firefox_options = FirefoxOptions()
    firefox_options = webdriver.Firefox(options=firefox_options)
    firefox_options.maximize_window()
    firefox_options.implicitly_wait(10)
    
    yield firefox_options
    firefox_options.quit()


@pytest.fixture
def base_url():
    """Базовый URL приложения"""
    return "https://stellarburgers.education-services.ru/"

@pytest.fixture(scope="session")
def api_client(base_url):
    """Фикстура для работы с API"""
    from api.stellarburgers_api import StellarBurgersAPI
    return StellarBurgersAPI(base_url)