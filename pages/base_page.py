from selenium.webdriver.support import expected_conditions
from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.common.action_chains import ActionChains
from data import *


class BasePage:

    def __init__(self, driver: WebDriver):
        self.driver = driver
        self.timeout = 5
        self.wait = WebDriverWait(self.driver, self.timeout)

    def go_to_url(self, url):
        self.driver.get(url)

    def find_element_with_wait(self, locator):
        self.wait.until(expected_conditions.visibility_of_element_located(locator))
        return self.driver.find_element(*locator)
    
    def find_elements_with_wait(self, locator):
        self.wait.until(expected_conditions.visibility_of_element_located(locator))
        return self.driver.find_elements(*locator)
    
    def wait_until_clickable(self, locator, timeout=10):
        return WebDriverWait(self.driver, timeout).until(expected_conditions.element_to_be_clickable(locator))
    
    def wait_until_invisibility(self, locator, timeout=15):
        return  WebDriverWait(self.driver, timeout).until(expected_conditions.invisibility_of_element_located((locator)))
    
    def click_to_element(self, some):
        self.wait.until(expected_conditions.element_to_be_clickable(some))
        self.driver.find_element(*some).click()

    def add_text_to_element(self, locator, text):
        self.find_element_with_wait(locator).send_keys(text)   

    def get_text_from_element(self, locator):
        return self.find_element_with_wait(locator).text
    
    def get_input_value(self, locator):
        return self.find_element_with_wait(locator).get_attribute('value')
    
    def drag_and_drop(self, locator_from, locator_to):
        elem_from = self.find_element_with_wait(locator_from)
        elem_to = self.find_element_with_wait(locator_to)

        ActionChains(self.driver).drag_and_drop(elem_from, elem_to).perform()

    def drag_and_drop_element(self, source_element, target_element):
        script = """
        function simulateHTML5DragAndDrop(sourceNode, destinationNode) {
            var dataTransfer = new DataTransfer();
            
            var dragStartEvent = new DragEvent('dragstart', {
                bubbles: true,
                cancelable: true,
                dataTransfer: dataTransfer
            });
            sourceNode.dispatchEvent(dragStartEvent);
            
            var dropEvent = new DragEvent('drop', {
                bubbles: true,
                cancelable: true,
                dataTransfer: dataTransfer
            });
            destinationNode.dispatchEvent(dropEvent);
            
            var dragEndEvent = new DragEvent('dragend', {
                bubbles: true,
                cancelable: true,
                dataTransfer: dataTransfer
            });
            sourceNode.dispatchEvent(dragEndEvent);
        }
        
        simulateHTML5DragAndDrop(arguments[0], arguments[1]);
        """
        self.driver.execute_script(script, source_element, target_element)   

    def universal_drag_and_drop(self, source_locator, target_locator):
        source = self.find_element_with_wait(source_locator)
        target = self.find_element_with_wait(target_locator)
        self.drag_and_drop_element(source, target)
        
        return True        

    def is_element_highlighted(self, locator):
        element = self.find_element_with_wait(locator)
        border_color = element.value_of_css_property("border-color")
        is_highlighted = (
            border_color != "rgb(206, 212, 218)")
        
        return is_highlighted  
    
    def click_on_element(self, locator):        
        target = self.wait_until_clickable(locator)
        actions = ActionChains(self.driver)
        actions.move_to_element(target).click().perform()
        return target
  
    def smart_click(self, locator):        
        target = self.wait_until_clickable(locator)
        # Определяем браузер
        browser_name = self.driver.capabilities.get('browserName', '').lower()
        
        if 'chrome' in browser_name:
            # Для Chrome - JavaScript клик
            self.driver.execute_script("arguments[0].click();", target)
        else:
            # Для Firefox - ActionChains
           actions = ActionChains(self.driver)
           actions.move_to_element(target).click().perform()
        
        return target
    
