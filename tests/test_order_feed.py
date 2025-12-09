from pages.order_feed_page import OrderFeedPage
import allure
from data import *


class TestOrderFeedPage:
    @allure.title('Открытие всплывающего окна с деталями заказа')
    def test_click_to_order_card(self, driver):
        order_page = OrderFeedPage(driver)
        order_page.go_to_url(orders_url)
        
        result = order_page.click_to_order_card()

        assert result["compound_text"] == "Cостав"

    @allure.title('Отображение на странице Лента заказов заказа пользователя')
    def test_get_number_order(self, auth_user, created_order):
        created_order_number = created_order["number_order"] 
        order_page = OrderFeedPage(auth_user.driver)
        order_page.go_to_url(orders_url)
        
        result = order_page.get_number_order()
        page_order_number = result["number_order_text"]

        assert page_order_number == created_order_number

    @allure.title('Увеличение счетчика "Выполнено за всё время"')
    def test_get_count_orders(self, auth_main_page):
 
        order_feed_page = OrderFeedPage(auth_main_page.driver)
        order_feed_page.go_to_url(orders_url)   
        # Получаем начальный счетчик
        before = order_feed_page.get_count_orders()
        before_count = before["number_order_text"] 
        # Создаем заказ 
        auth_main_page.go_to_url(main_url)
        auth_main_page.check_order()
        #  Возвращаемся на ленту заказов
        order_feed_page.go_to_url(orders_url) 
        after = order_feed_page.get_count_orders()
        after_count = after["number_order_text"]

        assert after_count > before_count

    @allure.title('Увеличение счетчика "Выполнено за сегодня"')
    def test_get_count_orders_today(self, auth_main_page):
        order_feed_page = OrderFeedPage(auth_main_page.driver)
        order_feed_page.go_to_url(orders_url)

        before = order_feed_page.get_count_orders_today()
        before_count = before["number_order_text"]

        auth_main_page.go_to_url(main_url)
        auth_main_page.check_order()
        order_feed_page.go_to_url(orders_url)
        
        after = order_feed_page.get_count_orders_today()
        after_count = after["number_order_text"]

        assert after_count > before_count  

    @allure.title('Отображение номера заказа на детали "В работе"')
    def test_get_number_at_work(self, auth_user, created_order):
        created_order_number = created_order["number_order"] 
        order_page = OrderFeedPage(auth_user.driver)
        order_page.go_to_url(orders_url)
        
        result = order_page.get_number_at_work()
        page_order_number = result["number_order_text"]

        assert page_order_number == created_order_number      