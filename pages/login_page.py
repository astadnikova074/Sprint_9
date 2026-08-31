import allure

from locators.login_page_locators import LoginPageLocators
from pages.base_page import BasePage


class LoginPage(BasePage):

    @allure.step('Ожидание загрузки страницы авторизации')
    def wait_page_title(self):
        return self.wait_visible(LoginPageLocators.login_title)

    @allure.step('Получить текст заголовка страницы авторизации')
    def get_page_title(self):
        return self.get_text(LoginPageLocators.login_title)

    @allure.step('Заполнить поле "email"')
    def input_email(self, email):
        self.send_keys(LoginPageLocators.email_field, email)

    @allure.step('Заполнить поле "password"')
    def input_password(self, password):
        self.send_keys(LoginPageLocators.password_field, password)

    @allure.step('Нажать на кнопку авторизации')
    def click_login_button(self):
        self.click(LoginPageLocators.login_button)

    @allure.step('Ожидание загрузки формы авторизации')
    def wait_login_form(self):
        return self.wait_visible(LoginPageLocators.login_button)

    @allure.step('Проверить, что отображается форма авторизации')
    def is_login_form_displayed(self):
        return self.is_element_displayed(LoginPageLocators.login_button)
