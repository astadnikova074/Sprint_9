import allure

from helpers import generation_user_data
from pages.login_page import LoginPage
from pages.main_page import MainPage
from pages.registration_page import RegistrationPage


@allure.feature('Создание аккаунта')
class TestRegistration:
    @allure.title('Создание аккаунта')
    def test_create_account(self, driver):
        data = generation_user_data()
        main_page = MainPage(driver)
        main_page.wait_main_page_header()
        main_page.click_registration_link()
        registration_page = RegistrationPage(driver)
        registration_page.wait_page_title()
        registration_page.input_first_name(data['first_name'])
        registration_page.input_last_name(data['last_name'])
        registration_page.input_username(data['username'])
        registration_page.input_email(data['email'])
        registration_page.input_password(data['password'])
        registration_page.click_create_account_button()
        login_page = LoginPage(driver)
        assert login_page.is_login_form_displayed()
