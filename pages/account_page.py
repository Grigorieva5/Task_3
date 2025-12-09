from pages.base_page import BasePage
from locators.account_locators import *
import allure
from data import *


class AccountPage(BasePage):

    @allure.step('Восстановление пароля')
    def restore_password_account(self, data):
        self.click_to_element(RESTORE_PASSWORD_BUTTON)
        self.add_text_to_element(EMAIL_TEXT, data["email"])
        self.click_to_element(RESTORE_BUTTON)
        self.add_text_to_element(INPUT_PASSWORD, data["password"])
        border_after = self.is_element_highlighted(INPUT_PASSWORD)
        visible_text = self.get_input_value(INPUT_PASSWORD)
        
        return {"visible_text": visible_text,
                "is_highlighted": border_after}
    
    @allure.step('Переход в личный кабинет авторизованного пользователя')
    def check_personal_account(self, data):
        self.add_text_to_element(EMAIL_TEXT, data["email"])
        self.add_text_to_element(INPUT_PASSWORD, data["password"])
        self.click_to_element(ENTRANCE_BUTTON)
        self.wait_until_invisibility(OVERLEY_SELECTOR)
        self.wait_until_clickable(PERSONAL_ACCOUNT_BUTTON)
        self.click_on_element(PERSONAL_ACCOUNT_BUTTON)
        profile_button_text = self.get_text_from_element(PROFILE_BUTTON)
        history_orders_button_text = self.get_text_from_element(HISTORY_ORDERS_BUTTON)
        exit_button_text = self.get_text_from_element(EXIT_BUTTON)

        return {"profile_button_text": profile_button_text,
                "history_orders_button_text": history_orders_button_text,
                "exit_button_text": exit_button_text
                }
    
    @allure.step('Переход в историю заказов авторизованного пользователя')
    def check_history_orders(self):
        self.wait_until_invisibility(OVERLEY_SELECTOR)
        self.wait_until_clickable(PERSONAL_ACCOUNT_BUTTON)
        self.click_to_element(HISTORY_ORDERS_BUTTON)
        self.find_elements_with_wait(STATUS_DONE_TEXT)
        orders_status_text = self.get_text_from_element(STATUS_DONE_TEXT)
        orders_count = len(self.find_elements_with_wait(LIST_ORDERS))

        return {"orders_status_text":orders_status_text, "orders_count": orders_count}
    
    @allure.step('Выход из аккаунта')
    def click_to_exit(self):
        self.wait_until_invisibility(OVERLEY_SELECTOR)
        self.wait_until_clickable(PERSONAL_ACCOUNT_BUTTON)
        self.click_on_element(EXIT_BUTTON)
        self.find_elements_with_wait(ENTRANCE_BUTTON)
        self.find_elements_with_wait(EMAIL_TEXT)
        self.find_elements_with_wait(INPUT_PASSWORD)
        login_button = len(self.find_elements_with_wait(ENTRANCE_BUTTON)) > 0
        email_field = len(self.find_elements_with_wait(EMAIL_TEXT)) > 0
        password_field = len(self.find_elements_with_wait(INPUT_PASSWORD)) > 0

        return login_button and email_field and password_field
