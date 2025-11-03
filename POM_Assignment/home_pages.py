from selenium.webdriver.common.by import By

class HomePage:
    def __init__(self, driver):
        self.driver = driver
        self.cart_icon = (By.CLASS_NAME, "shopping_cart_badge")

    def add_product_to_cart(self, product_name):
        add_button = self.driver.find_element(By.XPATH, f"//div[text()='{product_name}']/ancestor::div[@class='inventory_item']//button")
        add_button.click()

    def get_cart_badge_count(self):
        return self.driver.find_element(*self.cart_icon).text
