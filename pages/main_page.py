import time
from pages.base_page import BasePage
from locators.account_locators import *
from locators.main_locators import *
import allure
from data import *


class MainPage(BasePage):

    @allure.step('Открытие страницы "Конструктор"')
    def click_to_constructor(self):
        self.click_to_element(CONSTRUCTOR_BUTTON)
        self.wait_until_clickable(BUNS_BUTTON)
        buns_text = self.get_text_from_element(BUNS_BUTTON)
        sauce_text = self.get_text_from_element(SAUCES_BUTTON)
        fillings_text = self.get_text_from_element(FILLINGS_BUTTON)
        
        return {"buns_text": buns_text,
                "sauce_text": sauce_text,
                "fillings_text": fillings_text}
    
    @allure.step('Открытие страницы "Лента заказов"')
    def click_to_order_feed(self):
        self.click_to_element(ORDER_FEED_BUTTON)
        self.find_element_with_wait(ORDER_FEED_TITLE_TEXT)
        completed_all_time_text = self.get_text_from_element(COMPLETED_OVER_ALL_TIME_TEXT)
        order_feed_text = self.get_text_from_element(ORDER_FEED_TITLE_TEXT)
        
        return {"completed_all_time_text": completed_all_time_text,
                "order_feed_text": order_feed_text}
    
    @allure.step('Открытие попапа с информацией об ингредиенте')
    def click_to_ingredient(self):
        self.click_to_element(FIRST_BUN_BUTTON)
        self.find_element_with_wait(DETAILS_INGREDIENT_TEXT)
        details_ingredient_text = self.get_text_from_element(DETAILS_INGREDIENT_TEXT)
        bun_text = self.get_text_from_element(FIRST_BUN_BUTTON)
        
        return {"details_ingredient_text": details_ingredient_text,
                "bun_text": bun_text}
    
    @allure.step('Закрытие попапа с информацией об ингредиенте')
    def click_to_close(self):
        try:
            self.click_to_element(FIRST_BUN_BUTTON)
            self.find_element_with_wait(DETAILS_INGREDIENT_TEXT)
            self.click_to_element(X_BUTTON)
            self.wait_until_invisibility(DETAILS_INGREDIENT_TEXT)
            return True
        except:
            return False
        
    @allure.step('При добавлении ингредиента в заказ, увеличивается каунтер данного ингредиента')
    def set_counter(self):
        before_counter = self.get_text_from_element(COUNTER)
        self.universal_drag_and_drop(FIRST_BUN_BUTTON, BURGER_CONSTRUCTOR)
        after_counter = self.get_text_from_element(COUNTER)
        
        return {"before_counter": int(before_counter),
                "after_counter": int(after_counter)}    
    
    @allure.step('Залогиненный пользователь может оформить заказ')
    def check_order(self):
        self.find_element_with_wait(FIRST_BUN_BUTTON)
        self.universal_drag_and_drop(FIRST_BUN_BUTTON, BURGER_CONSTRUCTOR)
        self.smart_click(FILLINGS_BUTTON)
        self.find_element_with_wait(FIRST_FILLINGS_BUTTON)
        self.universal_drag_and_drop(FIRST_FILLINGS_BUTTON, BURGER_CONSTRUCTOR)
        self.smart_click(DESIGN_ORDER_BUTTON)
        self.find_element_with_wait(IDENTIFIER_TEXT)

        number_element = self.driver.find_element(*NUMBER_ORDER)
        # Ожидание максимум 10 секунд
        for _ in range(20):
            current_text = number_element.text.strip()
            if current_text != "9999":
                break
            time.sleep(0.5)
            
        identifier_text = self.get_text_from_element(IDENTIFIER_TEXT)
        number_order = self.get_text_from_element(NUMBER_ORDER)
        
        return {"identifier_text": identifier_text,
                "number_order": int(number_order)}   

    