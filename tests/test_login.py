import allure

from pages.login_page import LoginPage
from pages.main_page import MainPage


@allure.feature('Авторизация')
class TestLogin:
    @allure.title('Авторизация пользователя')
    def test_login(self, driver, user):
        main_page = MainPage(driver)
        main_page.wait_main_page_header()
        main_page.click_login_link()
        login_page = LoginPage(driver)
        login_page.wait_page_title()
        login_page.input_email(user['username'])
        login_page.input_password(user['password'])
        login_page.click_login_button()
        main_page.wait_main_page_header()
        assert main_page.is_logout_link_displayed()
