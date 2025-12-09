from pages.base_page import BasePage
from locators.order_feed_locators import *
import allure
from data import *


class OrderFeedPage(BasePage):

    @allure.step('Если кликнуть на заказ, откроется всплывающее окно с деталями')
    def click_to_order_card(self):
        self.find_elements_with_wait(ORDER_CARD)
        self.click_on_element(ORDER_CARD)
        self.find_element_with_wait(COMPOUND_TEXT)
        compound_text = self.get_text_from_element(COMPOUND_TEXT)
        
        return {"compound_text": compound_text}

    @allure.step('Заказы пользователя отображаются на странице Лента заказов')
    def get_number_order(self):
        self.find_element_with_wait(NUMBER_OREDER_TEXT)
        number_order_text = self.get_text_from_element(NUMBER_OREDER_TEXT)
        number_order_text = number_order_text[2:]
        
        return {"number_order_text": int(number_order_text)}
    
    @allure.step('При создании нового заказа счётчик "Выполнено за всё время" увеличивается')
    def get_count_orders(self):
        self.find_element_with_wait(COUNT_ORDERS)
        number_order_text = self.get_text_from_element(COUNT_ORDERS)
        
        return {"number_order_text": int(number_order_text)}
    
    @allure.step('При создании нового заказа счётчик "Выполнено за сегодня" увеличивается')
    def get_count_orders_today(self):
        self.find_element_with_wait(COUNT_ORDERS_TODAY)
        number_order_text = self.get_text_from_element(COUNT_ORDERS_TODAY)
        
        return {"number_order_text": int(number_order_text)}
    
    @allure.step('после оформления заказа его номер появляется в разделе "В работе"')
    def get_number_at_work(self):
        self.find_element_with_wait(NUMBER_AT_WORK)
        number_order_text = self.get_text_from_element(NUMBER_AT_WORK)
        number_order_text = number_order_text[1:]
        
        return {"number_order_text": int(number_order_text)}
    