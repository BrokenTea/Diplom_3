import requests
import time 

class StellarBurgersAPI:
    def __init__(self, base_url="https://stellarburgers.education-services.ru/"):
        self.base_url = base_url
        self.session = requests.Session()
    
    def register_user(self, email, password, name):
        """Регистрация пользователя для подготовки тестовых данных"""
        url = f"{self.base_url}api/auth/register"
        payload = {
            "email": email,
            "password": password,
            "name": name
        }
        response = self.session.post(url, json=payload)
        return response
    
    def delete_user(self, access_token):
        """Удаление пользователя (очистка данных)"""
        url = f"{self.base_url}api/auth/user"
        headers = {"Authorization": access_token}
        response = self.session.delete(url, headers=headers)
        return response
    
    def login_user(self, email, password):
        """Авторизация пользователя"""
        url = f"{self.base_url}api/auth/login"
        payload = {
            "email": email,
            "password": password
        }
        response = self.session.post(url, json=payload)
        return response

    def get_ingredients(self):
        """Получить список доступных ингредиентов"""
        url = f"{self.base_url}api/ingredients"
        response = self.session.get(url)
        return response
    
    def create_order(self, access_token, ingredients):
        """Создание заказа"""
        url = f"{self.base_url}api/orders"
        headers = {"Authorization": access_token}
        payload = {"ingredients": ingredients}
        response = self.session.post(url, headers=headers, json=payload)
        return response
    
    def get_all_orders(self):
        """Получить все заказы"""
        url = f"{self.base_url}api/orders/all"
        response = self.session.get(url)
        return response
    
    def create_order_with_new_user(self):
        # 1. Создать пользователя
        test_email = f"test_{int(time.time())}@example.com"
        test_password = "password123"
        test_name = "Test User"
        
        register_response = self.register_user(test_email, test_password, test_name)
        access_token = register_response.json()["accessToken"]
        
        # 2. Авторизоваться
        login_response = self.login_user(test_email, test_password)
        
        # 3. Получить ингредиенты
        ingredients_response = self.get_ingredients()
        ingredients_data = ingredients_response.json()
        ingredient_ids = [item["_id"] for item in ingredients_data["data"][:2]]
        
        # 4. Создать заказ
        order_response = self.create_order(access_token, ingredient_ids)
        order_data = order_response.json()
        order_number = order_data["order"]["number"]
        
        # 5. Получить все заказы
        all_orders_response = self.get_all_orders()
        
        # 6. Удалить пользователя
        self.delete_user(access_token)
        
        return order_number