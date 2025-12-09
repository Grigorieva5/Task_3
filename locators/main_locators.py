from selenium.webdriver.common.by import By


CONSTRUCTOR_BUTTON = By.XPATH, "//p[text()='Конструктор']"
SAUCES_BUTTON = By.XPATH, "//span[text()='Соусы']"
BUNS_BUTTON = By.XPATH, "//span[text()='Булки']"
FILLINGS_BUTTON = By.XPATH, "//span[text()='Начинки']"

ORDER_FEED_BUTTON = By.XPATH, "//p[text()='Лента Заказов']"

COMPLETED_OVER_ALL_TIME_TEXT = By.XPATH, "//p[contains(text(), 'Выполнено за все время')]"
ORDER_FEED_TITLE_TEXT = By.XPATH, "//h1[text()='Лента заказов']"

FIRST_BUN_BUTTON = By.XPATH, "//p[text()='Флюоресцентная булка R2-D3']"
FIRST_FILLINGS_BUTTON = By.XPATH, "//p[text()='Мясо бессмертных моллюсков Protostomia']"

DETAILS_INGREDIENT_TEXT = By.XPATH, "//h2[text()='Детали ингредиента']"

X_BUTTON = By.XPATH, ".//button[@class='Modal_modal__close_modified__3V5XS Modal_modal__close__TnseK']"

BURGER_CONSTRUCTOR = By.XPATH, ".//ul[@class='BurgerConstructor_basket__list__l9dp_']"
COUNTER = By.XPATH, ".//p[@class='counter_counter__num__3nue1'][1]"

DESIGN_ORDER_BUTTON = By.XPATH, "//button[contains(@class, 'button_button__33qZ0') and text()='Оформить заказ']"
IDENTIFIER_TEXT = By.XPATH, "//p[text()='идентификатор заказа']"
NUMBER_ORDER = By.XPATH, "//h2[@class='Modal_modal__title_shadow__3ikwq Modal_modal__title__2L34m text text_type_digits-large mb-8']"
