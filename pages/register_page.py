# pages/register_page.py

from utils.random_data import generate_random_email, generate_random_password, generate_random_string
from pages.base_page import BasePage
from selenium.webdriver.common.by import By


class RegisterPage(BasePage):

    def generate_random_email(self):
        return generate_random_email()

    def generate_random_password(self):
        return generate_random_password()

    def generate_random_security_answer(self):
        return generate_random_string(12)

    def fill_registration_form(self):
        email = self.generate_random_email()
        password = self.generate_random_password()
        answer = self.generate_random_security_answer()

        self.send_keys(By.XPATH, "//div/input[@aria-label='Email address field']", email)
        self.send_keys(By.XPATH, "//div/input[@aria-label='Field for the password']", password)
        self.send_keys(By.XPATH, "//div/input[@aria-label='Field to confirm the password']", password)
        self.click_element(By.CSS_SELECTOR, 'mat-select')
        self.click_element(By.CSS_SELECTOR, 'mat-option')
        self.send_keys(By.XPATH, "//div/input[@aria-label='Field for the answer to the security question']", answer)

        return email, password

    def submit_registration(self):
        self.click_element(By.ID, 'registerButton')
