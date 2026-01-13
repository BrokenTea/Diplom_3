from selenium.webdriver.common.by import By
from .base_page import BasePage
from selenium.webdriver import ActionChains
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class MainPage(BasePage):
    # Локаторы для навигации
    CONSTRUCTOR_BUTTON = (By.XPATH, "//p[text()='Конструктор']/parent::a")
    LOGO_BUTTON = (By.XPATH, "//div[contains(@class, 'AppHeader_header__logo')]")
    
    # Локаторы для проверки конструктора
    ASSEMBLE_BURGER_TITLE = (By.XPATH, "//h1[text()='Соберите бургер']")
    
    # Локатор кнопки "Лента Заказов"
    ORDER_FEED_BUTTON = (By.XPATH, "//p[text()='Лента Заказов']/parent::a")

    # Локаторы для ингредиентов и модального окна
    INGREDIENT_ITEM = (By.XPATH, "//div[contains(@class, 'BurgerIngredient_ingredient')]")  # Любой ингредиент
    INGREDIENT_MODAL = (By.CSS_SELECTOR, ".Modal_modal__P3_V5")  # Модальное окно
    MODAL_TITLE = (By.XPATH, "//div[contains(@class, 'Modal_header')]//h2")  # Заголовок модалки
    MODAL_CLOSE_BUTTON = (By.XPATH, "//div[contains(@class, 'Modal_modal__')]//button")  # Кнопка закрытия

    # Локаторы для счетчиков ингредиентов
    INGREDIENT_COUNTER = (By.XPATH, ".//div[contains(@class, 'BurgerIngredients_ingredients__list__2A-mT')]//div[contains(@class, 'counter_counter__num__3nue1')]")
    BURGER_CONSTRUCTOR = (By.XPATH, "//div[contains(@class, 'BurgerConstructor_basket')]")  # Конструктор бургера
    FIRST_INGREDIENT = (By.XPATH, "(//div[contains(@class, 'BurgerIngredient_ingredient')])[1]")  # Первый ингредиент
    
    def __init__(self, driver, url):
        super().__init__(driver, url)
    
    def click_constructor_button(self):
        """Клик по кнопке 'Конструктор'"""
        self.click_element(self.CONSTRUCTOR_BUTTON)
    
    def is_constructor_button_present(self):
        """Проверка наличия кнопки 'Конструктор' на странице"""
        return self.is_element_present(self.CONSTRUCTOR_BUTTON)
    
    def click_logo_button(self):
        """Клик по логотипу"""
        self.click_element(self.LOGO_BUTTON)
    
    def is_constructor_opened(self):
        """Проверка, что открыт конструктор"""
        return self.is_element_present(self.ASSEMBLE_BURGER_TITLE)
    
    def click_order_feed_button(self):
        """Клик по кнопке 'Лента Заказов'"""
        self.click_element(self.ORDER_FEED_BUTTON)
    
    def is_order_feed_button_present(self):
        """Проверка наличия кнопки 'Лента Заказов' на странице"""
        return self.is_element_present(self.ORDER_FEED_BUTTON)
    
    def click_ingredient(self):
        """Клик по первому ингредиенту"""
        self.click_element(self.INGREDIENT_ITEM)
    
    def is_ingredient_modal_opened(self):
        """Проверяет, открыто ли модальное окно через CSS-свойства"""
        try:
            modal = self.driver.find_element(By.CSS_SELECTOR, ".Modal_modal__P3_V5")
            opacity = self.driver.execute_script(
                "return window.getComputedStyle(arguments[0]).opacity;", 
                modal
            )
            display = self.driver.execute_script(
                "return window.getComputedStyle(arguments[0]).display;", 
                modal
            )
            return float(opacity) > 0 and display != "none"
        except Exception as e:
            return False
            
    def get_modal_title(self):
        """Получить заголовок модального окна"""
        return self.get_text(self.MODAL_TITLE)
    
    def close_ingredient_modal(self):
        """Закрыть модальное окно"""
        self.click_element(self.MODAL_CLOSE_BUTTON)

    def get_ingredient_counter(self, ingredient_element):
        """Получить значение счетчика у ингредиента"""
        wait = WebDriverWait(self.driver, 10)
        
        counter_element = wait.until(
            EC.presence_of_element_located((By.CLASS_NAME, "counter_counter__num__3nue1"))
        )
        initial_value = int(counter_element.text)
        return initial_value

    def drag_and_drop_ingredient_to_constructor(self):
        """Перетащить ингредиент в конструктор"""
        # Находим ингредиент для перетаскивания
        ingredient = self.find_element(self.FIRST_INGREDIENT)
        
        # Находим область конструктора бургера
        constructor = self.driver.find_element(By.XPATH, "//div[contains(@class, 'BurgerConstructor')]")
        # JavaScript для эмуляции событий drag and drop        
        js_script = """
            function createEvent(type) {
                var event = document.createEvent('CustomEvent');
                event.initCustomEvent(type, true, true, null);
                event.dataTransfer = {
                    data: {},
                    setData: function(key, value) {
                        this.data[key] = value;
                    },
                    getData: function(key) {
                        return this.data[key];
                    }
                };
                return event;
            }
            
            var source = arguments[0];
            var target = arguments[1];
            
            source.dispatchEvent(createEvent('dragstart'));
            target.dispatchEvent(createEvent('dragenter'));
            target.dispatchEvent(createEvent('dragover'));
            target.dispatchEvent(createEvent('drop'));
            source.dispatchEvent(createEvent('dragend'));
            """
            
        self.driver.execute_script(js_script, ingredient, constructor)

    def get_first_ingredient_with_counter(self):
        """Получить первый ингредиент и его счетчик"""
        ingredient = self.find_element(self.FIRST_INGREDIENT)
        return ingredient, self.get_ingredient_counter(ingredient)    