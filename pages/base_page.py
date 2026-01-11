from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class BasePage:
    def __init__(self, driver, url):
        self.driver = driver
        self.url = url
    
    def open(self):
        self.driver.get(self.url)
    
    def find_element(self, locator, timeout=10):
        return WebDriverWait(self.driver, timeout).until(
            EC.presence_of_element_located(locator),
            message=f"Не найден элемент: {locator}"
        )
    
    def click_element(self, locator, timeout=10):
        element = self.find_element(locator, timeout)
        element.click()
    
    def get_text(self, locator, timeout=10):
        element = self.find_element(locator, timeout)
        return element.text
    
    def is_element_present(self, locator, timeout=10):
        try:
            self.find_element(locator, timeout)
            return True
        except:
            return False

    def find_elements(self, locator, timeout=5):
        return WebDriverWait(self.driver, timeout).until(
            EC.presence_of_all_elements_located(locator)
        )