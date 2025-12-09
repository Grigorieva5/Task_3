from pages.main_page import MainPage
import allure
from data import *


class TestMainPage:
    @allure.title('Переход на страницу Конструктор')
    def test_click_to_constructor(self, driver):
        main_page = MainPage(driver)
        main_page.go_to_url(login_url)
        
        result = main_page.click_to_constructor()

        assert (result["buns_text"] == "Булки" and 
                result["sauce_text"] == "Соусы" and
                result["fillings_text"] == "Начинки")
        
    @allure.title('Переход на страницу Лента заказов')
    def test_click_to_order_feed(self, driver):
        main_page = MainPage(driver)
        main_page.go_to_url(login_url)
        
        result = main_page.click_to_order_feed()

        assert (result["order_feed_text"] == "Лента заказов" and 
                result["completed_all_time_text"] == "Выполнено за все время:")   
        
    @allure.title('Открытие попапа с детальной информацией об ингредиенте')
    def test_click_to_ingredient(self, driver):
        main_page = MainPage(driver)
        main_page.go_to_url(main_url)
        
        result = main_page.click_to_ingredient()

        assert (result["details_ingredient_text"] == "Детали ингредиента" and 
                result["bun_text"] == "Флюоресцентная булка R2-D3")  

    @allure.title('Закрытие попапа с детальной информацией об ингредиенте')
    def test_click_to_close(self, driver):
        main_page = MainPage(driver)
        main_page.go_to_url(main_url)
        
        result = main_page.click_to_close()

        assert result == True  

    @allure.title('Увеличение каунтера')
    def test_set_counter(self, driver):
        main_page = MainPage(driver)
        main_page.go_to_url(main_url)
        
        result = main_page.set_counter()

        assert result["before_counter"]<result["after_counter"] 

    @allure.title('Оформление заказа')
    def test_check_order(self, auth_main_page):
        main_page = auth_main_page
        main_page.go_to_url(main_url)
        
        result = main_page.check_order()

        assert result["identifier_text"] == "идентификатор заказа" and result["number_order"] != 0