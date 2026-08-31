import os

import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options

from constants import URL
from helpers import generation_user_data
from pages.login_page import LoginPage
from pages.main_page import MainPage
from pages.registration_page import RegistrationPage


class WebdriverFactory:

    @staticmethod
    def get_webdriver():
        options = Options()
        options.add_argument('--window-size=1920,1080')
        remote_url = os.getenv('SELENOID_URL')
        if remote_url:
            options.add_argument('--headless')
            options.add_argument('--no-sandbox')
            options.add_argument('--disable-dev-shm-usage')
            return webdriver.Remote(command_executor=remote_url, options=options)
        return webdriver.Chrome(options=options)


@pytest.fixture
def driver():
    driver = WebdriverFactory.get_webdriver()
    driver.get(URL)
    yield driver
    driver.quit()


@pytest.fixture
def user(driver):
    data = generation_user_data()
    main_page = MainPage(driver)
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
    login_page.wait_login_form()
    driver.get(URL)
    return data


@pytest.fixture
def login_user(driver, user):
    data = user
    main_page = MainPage(driver)
    main_page.click_login_link()
    login_page = LoginPage(driver)
    login_page.wait_page_title()
    login_page.input_email(data['username'])
    login_page.input_password(data['password'])
    login_page.click_login_button()
    main_page.wait_main_page_header()
    return driver
