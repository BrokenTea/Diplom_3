import pytest
import allure
import time
from pages.order_feed_page import OrderFeedPage


@allure.feature("Лента заказов")
class TestOrderFeed:
    
    @allure.title("Тест: Счетчик 'Выполнено за всё время' увеличивается при новом заказе")
    def test_total_orders_counter_increases_on_new_order(self, driver, base_url):
        order_feed_page = OrderFeedPage(driver, base_url)
        order_feed_page.open()

        initial_counter = order_feed_page.get_total_orders_count()
        order_number = order_feed_page.create_simple_test_order()
        driver.refresh()
        new_counter = order_feed_page.get_total_orders_count()
        
        assert new_counter > initial_counter

    @allure.title("Тест: Счетчик 'Выполнено за сегодня' увеличивается при новом заказе")
    def test_today_orders_counter_increases_on_new_order(self, driver, base_url):
        order_feed_page = OrderFeedPage(driver, base_url)
        order_feed_page.open()

        initial_counter = order_feed_page.get_today_orders_count()
        order_number = order_feed_page.create_simple_test_order()
        driver.refresh()
        new_counter = order_feed_page.get_today_orders_count()
        
        assert new_counter > initial_counter

    @allure.title("Тест: Заказ появляется в разделе 'В работе' после оформления")
    def test_order_appears_in_progress_section(self, driver, base_url):
        order_feed_page = OrderFeedPage(driver, base_url)
        order_feed_page.open()
        
        created_order_number = order_feed_page.create_simple_test_order()
        found_order_number = order_feed_page.wait_for_order_in_progress()
        
        assert found_order_number == created_order_number