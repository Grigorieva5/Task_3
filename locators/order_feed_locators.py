from selenium.webdriver.common.by import By


ORDER_CARD = By.XPATH, "//a[@class='OrderHistory_link__1iNby']"
COMPOUND_TEXT = By.XPATH, "//p[text()='Cостав']"
NUMBER_OREDER_TEXT = By.XPATH, "//p[@class='text text_type_digits-default'][1]"
COUNT_ORDERS = By.XPATH, "//p[text()='Выполнено за все время:']/following-sibling::p[@class='OrderFeed_number__2MbrQ text text_type_digits-large']"
COUNT_ORDERS_TODAY = By.XPATH, "//p[text()='Выполнено за сегодня:']/following-sibling::p[@class='OrderFeed_number__2MbrQ text text_type_digits-large']"
NUMBER_AT_WORK = By.XPATH, "//li[@class='text text_type_digits-default mb-2']"
