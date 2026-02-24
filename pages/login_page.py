from selenium.webdriver.common.by import By
from pages.base_page import BasePage
from selenium.webdriver.support import expected_conditions as EC


class LoginPage(BasePage):

    username_field = (By.CSS_SELECTOR, 'input[placeholder="example@gmail.com"]')
    password_field = (By.CSS_SELECTOR, 'input[type="password"]')
    login_button = (By.CSS_SELECTOR, "button[type='submit']")
    title = (By.XPATH, "//h4[normalize-space()='Sistema de Votación Electrónico']")

    def set_username(self, username):
        self.wait.until(EC.visibility_of_element_located(self.username_field)).send_keys(username)

    def set_password(self, password):
        self.wait.until(EC.visibility_of_element_located(self.password_field)).send_keys(password)

    def click_login(self):
        self.wait.until(EC.element_to_be_clickable(self.login_button)).click()

    def get_title(self):
        return self.wait.until(EC.visibility_of_element_located(self.title)).text
