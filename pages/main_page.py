import allure

from locators.main_page_locators import MainPageLocators
from pages.base_page import BasePage


class MainPage(BasePage):

    @allure.step('Ждем загрузку главной страницы')
    def wait_main_page_header(self):
        return self.wait_visible(MainPageLocators.recipe_cards)

    @allure.step('Нажать на кнопку "Войти"')
    def click_login_link(self):
        self.click(MainPageLocators.login_link)

    @allure.step('Нажать на кнопку "Создать аккаунт"')
    def click_registration_link(self):
        self.click(MainPageLocators.registration_link)

    @allure.step('Нажать на вкладку "Создать рецепт"')
    def click_create_recipe_link(self):
        self.click(MainPageLocators.create_recipe_link)

    @allure.step('Проверить, что отображается кнопка "Выход"')
    def is_logout_link_displayed(self):
        return self.is_element_displayed(MainPageLocators.logout_link)
