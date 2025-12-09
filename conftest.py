import pytest
from selenium.webdriver.chrome.options import Options as ChromeOptions
from selenium.webdriver.firefox.options import Options as FirefoxOptions
from selenium import webdriver
from pages.account_page import AccountPage
from data import *
from locators.account_locators import *
from pages.main_page import MainPage
from locators.main_locators import *


@pytest.fixture(params=["chrome", "firefox"])
def driver(request):
    if request.param == "chrome":
        options = ChromeOptions()
        driver = webdriver.Chrome(options=options)
        driver.set_window_size(1920, 1080)
        DRIVER_NAME = "chrome"
    else:
        options = FirefoxOptions()
        driver = webdriver.Firefox(options=options)
        driver.set_window_size(1920, 1080)
        DRIVER_NAME = "firefox"

    yield driver

    driver.quit()   

@pytest.fixture
def auth_user(driver):
  
    account_page = AccountPage(driver)
    account_page.go_to_url(login_url)
    account_page.add_text_to_element(EMAIL_TEXT, user_data["email"])
    account_page.add_text_to_element(INPUT_PASSWORD, user_data["password"])
    account_page.click_to_element(ENTRANCE_BUTTON)
    account_page.wait_until_invisibility(OVERLEY_SELECTOR)
    account_page.wait_until_clickable(PERSONAL_ACCOUNT_BUTTON)
    account_page.click_on_element(PERSONAL_ACCOUNT_BUTTON)
    
    return  account_page

@pytest.fixture
def auth_main_page(auth_user):
    return MainPage(auth_user.driver) 

@pytest.fixture
def created_order(auth_user):
    main_page = MainPage(auth_user.driver)
    main_page.go_to_url(main_url)
 
    result = main_page.check_order()
    
    return result