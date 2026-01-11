from unittest.mock import Mock


class OrderFeedMock:
    """
    Мок-объект для тестирования ленты заказов.
    Используется для имитации данных заказов без реального API.
    """
    
    def __init__(self):
        self.mock_orders = []
        self.setup_mock_data()
    
    def setup_mock_data(self):
        """Настройка мок-данных для заказов"""
        self.mock_orders = [
            {
                "id": "12345",
                "name": "Флюоресцентный бургер",
                "status": "done",
                "number": 1,
                "createdAt": "2024-01-01T12:00:00.000Z",
                "ingredients": ["60d3b41abdacab0026a733c6", "60d3b41abdacab0026a733c7"]
            },
            {
                "id": "12346",
                "name": "Краторный бургер",
                "status": "pending",
                "number": 2,
                "createdAt": "2024-01-01T12:30:00.000Z",
                "ingredients": ["60d3b41abdacab0026a733c6"]
            }
        ]
    
    def get_orders(self):
        """Получить список заказов (мок)"""
        return Mock(return_value=self.mock_orders)
    
    def get_order_by_id(self, order_id):
        """Получить заказ по ID (мок)"""
        for order in self.mock_orders:
            if order["id"] == order_id:
                return Mock(return_value=order)
        return Mock(return_value=None)
    
    def create_mock_response(self, status_code=200, data=None):
        """Создать мок-ответ"""
        mock_response = Mock()
        mock_response.status_code = status_code
        mock_response.json.return_value = data or {"success": True, "orders": self.mock_orders}
        return mock_response