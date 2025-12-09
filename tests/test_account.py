from pages.account_page import AccountPage
import allure
from data import *


class TestAccountPage:
    @allure.title('Восстановление пароля: подсветка поля пароль и видимость пароля')
    @allure.description('Проверка, что при восстановлении пароля поле подсвечивается и пароль становится видимым')
    def test_restore_password_account(self, driver):
        account_page = AccountPage(driver)
        account_page.go_to_url(login_url)
        test_data = {
            "email": user_data["email"],
            "password": user_data["password"]}
        
        result = account_page.restore_password_account(test_data)

        assert result["visible_text"] == user_data["password"] and result["is_highlighted"] == True

    @allure.title('Переход в личный кабинет')
    @allure.description('Проверка, что при открытии личного кабинета отображаются три кнопки: Профиль, История заказов, Выход')
    def test_personal_account(self, driver):
        account_page = AccountPage(driver)
        account_page.go_to_url(login_url)
        test_data = {
            "email": user_data["email"],
            "password": user_data["password"]}
        
        result = account_page.check_personal_account(test_data)

        assert (result["exit_button_text"] == "Выход" and
                result["history_orders_button_text"] == "История заказов" and
                result["profile_button_text"] == "Профиль" 
            )
        
    @allure.title('Переход в историю заказов')
    @allure.description('Проверка, что при открытии истории заказов отображается список выполненных заказов')
    def test_history_orders(self, auth_user):
        account_page = auth_user

        result = account_page.check_history_orders()

        assert result["orders_status_text"] == "Выполнен" and result["orders_count"]>0

    @allure.title('Выход из аккаунта пользователя')
    @allure.description('Проверка, что при клике на кнопку "Выход" открывается сраница авторизации')
    def test_click_to_exit(self, auth_user):
        account_page = auth_user

        result = account_page.click_to_exit()

        assert result == True
                       