import allure

from locators.registration_page_locators import RegistrationPageLocators
from pages.base_page import BasePage


class RegistrationPage(BasePage):

    @allure.step('Ожидание загрузки страницы регистрации')
    def wait_page_title(self):
        return self.wait_visible(RegistrationPageLocators.registration_title)

    @allure.step('Заполнить поле "Имя"')
    def input_first_name(self, value):
        self.send_keys(RegistrationPageLocators.first_name_field, value)

    @allure.step('Заполнить поле "Фамилия"')
    def input_last_name(self, value):
        self.send_keys(RegistrationPageLocators.last_name_field, value)

    @allure.step('Заполнить поле "Имя пользователя"')
    def input_username(self, value):
        self.send_keys(RegistrationPageLocators.username_field, value)

    @allure.step('Заполнить поле "email"')
    def input_email(self, value):
        self.send_keys(RegistrationPageLocators.email_field, value)

    @allure.step('Заполнить поле "password"')
    def input_password(self, value):
        self.send_keys(RegistrationPageLocators.password_field, value)

    @allure.step('Нажать на кнопку "Создать аккаунт"')
    def click_create_account_button(self):
        self.click(RegistrationPageLocators.create_account_button)
