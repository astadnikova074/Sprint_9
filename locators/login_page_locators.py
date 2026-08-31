from selenium.webdriver.common.by import By


class LoginPageLocators:
    login_title = [By.XPATH, ".//h1"]
    email_field = [By.XPATH, ".//input[@name='email']"]
    password_field = [By.XPATH, ".//input[@name='password']"]
    login_button = [By.XPATH, ".//button[text()='Войти']"]
