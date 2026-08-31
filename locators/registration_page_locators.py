from selenium.webdriver.common.by import By


class RegistrationPageLocators:
    registration_title = [By.XPATH, ".//h1"]
    first_name_field = [By.XPATH, ".//input[@name='first_name']"]
    last_name_field = [By.XPATH, ".//input[@name='last_name']"]
    username_field = [By.XPATH, ".//input[@name='username']"]
    email_field = [By.XPATH, ".//input[@name='email']"]
    password_field = [By.XPATH, ".//input[@name='password']"]
    create_account_button = [By.XPATH, ".//button[text()='Создать аккаунт']"]
