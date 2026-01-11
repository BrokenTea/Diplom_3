import pytest
import allure
from pages.main_page import MainPage
from pages.order_feed_page import OrderFeedPage
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait

@allure.feature("Основная функциональность")
class TestMainPage:

    @allure.title("Тест: Кнопка 'Конструктор' присутствует на главной странице (Chrome)")
    def test_constructor_button_present_on_main_page_chrome(self, chrome_driver, base_url):
        driver = chrome_driver
        main_page = MainPage(driver, base_url)
        main_page.open()
        
        assert main_page.is_constructor_button_present()  
    
    @allure.title("Тест: Кнопка 'Конструктор' присутствует на главной странице (Firefox)")
    def test_constructor_button_present_on_main_page_firefox(self, firefox_driver, base_url):
        driver = firefox_driver
        main_page = MainPage(driver, base_url)
        main_page.open()
        
        assert main_page.is_constructor_button_present()

    @allure.title("Тест: Кнопка 'Лента Заказов' присутствует на главной странице (Chrome)")
    def test_order_feed_button_present_on_main_page_chrome(self, chrome_driver, base_url):
        driver = chrome_driver
        main_page = MainPage(driver, base_url)
        main_page.open()
        
        assert main_page.is_order_feed_button_present()
    
    @allure.title("Тест: Кнопка 'Лента Заказов' присутствует на главной странице (Firefox)")
    def test_order_feed_button_present_on_main_page_firefox(self, firefox_driver, base_url):
        driver = firefox_driver
        main_page = MainPage(driver, base_url)
        main_page.open()
        
        assert main_page.is_order_feed_button_present()
    
    @allure.title("Тест: Переход в конструктор по клику на 'Конструктор' на главной странице (Chrome)")
    def test_click_constructor_button_opens_constructor_page_on_main_page_chrome(self, chrome_driver, base_url):
        driver = chrome_driver
        main_page = MainPage(driver, base_url)
        main_page.open()
        main_page.click_constructor_button()
        
        assert main_page.is_constructor_opened()
    
    @allure.title("Тест: Переход в конструктор по клику на 'Конструктор' на главной странице (Firefox)")
    def test_click_constructor_button_opens_constructor_page_on_main_page_firefox(self, firefox_driver, base_url):
        driver = firefox_driver
        main_page = MainPage(driver, base_url)
        main_page.open()
        main_page.click_constructor_button()
        
        assert main_page.is_constructor_opened()

    @allure.title("Тест: Переход в конструктор по клику на 'Конструктор' из раздела «Ленты заказов»(Chrome)")
    def test_click_constructor_button_opens_constructor_page_from_order_feed_page_chrome(self, chrome_driver, base_url):
        driver = chrome_driver
        order_feed_page = OrderFeedPage(driver, base_url)
        main_page = MainPage(driver, base_url)
        
        order_feed_page.open()
        main_page.click_constructor_button()
        
        assert main_page.is_constructor_opened()
    
    @allure.title("Тест: Переход в конструктор по клику на 'Конструктор' из раздела «Ленты заказов»(Firefox)")
    def test_click_constructor_button_opens_constructor_page_from_order_feed_page_firefox(self, firefox_driver, base_url):
        driver = firefox_driver
        order_feed_page = OrderFeedPage(driver, base_url)
        main_page = MainPage(driver, base_url)
        
        order_feed_page.open()
        main_page.click_constructor_button()
        
        assert main_page.is_constructor_opened()

    @allure.title("Тест: Переход в ленту заказов по клику на 'Лента Заказов' на главной странице (Chrome)")
    def test_click_order_feed_button_opens_order_feed_page_on_main_page_chrome(self, chrome_driver, base_url):
        driver = chrome_driver
        main_page = MainPage(driver, base_url)
        order_feed_page = OrderFeedPage(driver, base_url)
        
        main_page.open()    
        main_page.click_order_feed_button()
        
        assert order_feed_page.is_order_feed_opened()

    @allure.title("Тест: Переход в ленту заказов по клику на 'Лента Заказов' на главной странице (Firefox)")
    def test_click_order_feed_button_opens_order_feed_page_on_main_page_firefox(self, firefox_driver, base_url):
        driver = firefox_driver
        main_page = MainPage(driver, base_url)
        order_feed_page = OrderFeedPage(driver, base_url)
        
        main_page.open()
        main_page.click_order_feed_button()
        
        assert order_feed_page.is_order_feed_opened()

    @allure.title("Тест: При клике на ингредиент открывается модальное окно с деталями (Chrome)")
    def test_click_ingredient_opens_modal_window_chrome(self, chrome_driver, base_url):
        driver = chrome_driver
        main_page = MainPage(driver, base_url)
        main_page.open()
        
        main_page.click_ingredient()
        
        assert main_page.is_ingredient_modal_opened()
    
    @allure.title("Тест: При клике на ингредиент открывается модальное окно с деталями (Firefox)")
    def test_click_ingredient_opens_modal_window_firefox(self, firefox_driver, base_url):
        driver = firefox_driver
        main_page = MainPage(driver, base_url)
        main_page.open()
        
        main_page.click_ingredient()
        
        assert main_page.is_ingredient_modal_opened()

    @allure.title("Тест: Всплывающее окно закрывается кликом по крестику (Chrome)")
    def test_modal_closes_on_close_button_click_chrome(self, chrome_driver, base_url):
        driver = chrome_driver
        main_page = MainPage(driver, base_url)
        main_page.open()
        
        main_page.click_ingredient()
        main_page.close_ingredient_modal()

        WebDriverWait(driver, 5).until(
            lambda d: not main_page.is_ingredient_modal_opened()
        )
        assert not main_page.is_ingredient_modal_opened()

    @allure.title("Тест: Всплывающее окно закрывается кликом по крестику (Firefox)")
    def test_modal_closes_on_close_button_click_firefox(self, firefox_driver, base_url):
        driver = firefox_driver
        main_page = MainPage(driver, base_url)
        main_page.open()

        main_page.click_ingredient()
        main_page.close_ingredient_modal()

        WebDriverWait(driver, 5).until(
            lambda d: not main_page.is_ingredient_modal_opened()
        )
        assert not main_page.is_ingredient_modal_opened()

    @allure.title("Тест: Счетчик ингредиента увеличивается при добавлении в заказ (Chrome)")
    def test_ingredient_counter_increases_on_add_chrome(self, chrome_driver, base_url):
        driver = chrome_driver
        main_page = MainPage(driver, base_url)
        main_page.open()

        ingredient_element, initial_counter = main_page.get_first_ingredient_with_counter()
        main_page.drag_and_drop_ingredient_to_constructor()
        new_counter = main_page.get_ingredient_counter(ingredient_element)
            
        assert new_counter == 2