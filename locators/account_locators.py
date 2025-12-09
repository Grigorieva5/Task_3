from selenium.webdriver.common.by import By


RESTORE_PASSWORD_BUTTON = By.XPATH, ".//a[text() ='Восстановить пароль']"
EMAIL_TEXT =  By.XPATH, '//label[text()="Email"]/following::input'
RESTORE_BUTTON = By.XPATH, "//button[text()='Восстановить']"
INPUT_PASSWORD = By.XPATH, '//label[text()="Пароль"]/following::input'
PERSONAL_ACCOUNT_BUTTON = By.XPATH, "//a[@href='/account']"
PROFILE_BUTTON = By.XPATH, "//a[text()='Профиль']"
HISTORY_ORDERS_BUTTON = By.XPATH, "//a[text() ='История заказов']"
EXIT_BUTTON = By.XPATH, "//button[text() ='Выход']"
ENTRANCE_BUTTON = By.XPATH, "//button[text()='Войти']"

OVERLEY_SELECTOR = By.CSS_SELECTOR, ".Modal_modal_overlay__x2ZCr"

LIST_ORDERS = By.CSS_SELECTOR, ".OrderHistory_listItem__2x95r"

STATUS_DONE_TEXT = By.XPATH, "//p[text() ='Выполнен']"