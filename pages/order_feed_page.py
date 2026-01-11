from selenium.webdriver.common.by import By
from .base_page import BasePage
from api.stellarburgers_api import StellarBurgersAPI
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class OrderFeedPage(BasePage):
    """Page Object для страницы ленты заказов"""
    
    # Локаторы
    ORDER_FEED_TITLE = (By.XPATH, "//h1[contains(text(), 'Лента заказов')]")
    ORDER_NUMBER = (By.XPATH, "//p[contains(@class, 'OrderFeed_number')]")
    DONE_ORDERS_SECTION = (By.XPATH, "//div[contains(@class, 'OrderFeed_done')]")
    PENDING_ORDERS_SECTION = (By.XPATH, "//div[contains(@class, 'OrderFeed_pending')]")
    TOTAL_ORDERS_COUNT = (By.XPATH, "//p[contains(text(), 'Выполнено за все время:')]/following-sibling::p")
    TODAY_ORDERS_COUNT = (By.XPATH, "//p[contains(text(), 'Выполнено за сегодня:')]/following-sibling::p")
    ORDER_IN_PROGRESS_LOCATOR = (By.CSS_SELECTOR, 
    ".OrderFeed_orderListReady__1YFem.OrderFeed_orderList__cBvyi "
    "li.text.text_type_digits-default.mb-2")


    def __init__(self, driver, url):
        super().__init__(driver, url)
        self.url = f"{url}feed"
        self.api = StellarBurgersAPI(base_url=url)  # Добавляем атрибут api
    
    def open(self):
        """Открыть страницу ленты заказов"""
        self.driver.get(self.url)
    
    def is_order_feed_opened(self):
        """Проверка, что открыта лента заказов"""
        return self.is_element_present(self.ORDER_FEED_TITLE)
    
    def get_order_numbers(self):
        """Получить номера заказов"""
        elements = self.driver.find_elements(*self.ORDER_NUMBER)
        return [elem.text for elem in elements if elem.text.strip()]
    
    def get_total_orders_count(self):
        """Получить значение счетчика 'Выполнено за всё время'"""
        element_total = self.find_element(self.TOTAL_ORDERS_COUNT)
        element = int(element_total.text)
        return element
    
    def get_today_orders_count(self):
        """Получить значение счетчика 'Выполнено за сегодня'"""
        element_today = self.find_element(self.TODAY_ORDERS_COUNT)
        element = int(element_today.text)
        return element
    
    def create_simple_test_order(self):
        """
        Просто создать тестовый заказ
        Возвращает номер заказа
        """
        # Используем метод из API
        order_number = self.api.create_order_with_new_user()
        return order_number
    
    def wait_for_order_in_progress(self, timeout=30):
        element = WebDriverWait(self.driver, timeout).until(
            EC.presence_of_element_located(self.ORDER_IN_PROGRESS_LOCATOR)
        )
        order_number = int(element.text.strip())
        return order_number