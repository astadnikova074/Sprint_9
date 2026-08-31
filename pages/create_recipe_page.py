import allure

from constants import IMAGE_PATH
from locators.create_recipe_page_locators import CreateRecipePageLocators
from pages.base_page import BasePage


class CreateRecipePage(BasePage):

    @allure.step('Заполнить поле "Название рецепта"')
    def input_name(self, value):
        self.send_keys(CreateRecipePageLocators.name_field, value)

    @allure.step('Заполнить поле "Время приготовления"')
    def input_cooking_time(self, value):
        self.send_keys(CreateRecipePageLocators.cooking_time_field, value)

    @allure.step('Заполнить поле "Описание рецепта"')
    def input_description(self, value):
        self.send_keys(CreateRecipePageLocators.description_field, value)

    @allure.step('Выбрать тег')
    def select_tag(self, index):
        self.wait_visible(CreateRecipePageLocators.tag_buttons)
        buttons = self.find_elements(CreateRecipePageLocators.tag_buttons)
        buttons[index].click()

    @allure.step('Добавить ингредиент из списка')
    def add_ingredient(self, ingredient_name, ingredient_amount):
        self.send_keys(CreateRecipePageLocators.ingredient_field, ingredient_name)
        item = self.wait_visible(CreateRecipePageLocators.ingredient_dropdown_items)
        item.click()
        self.send_keys(CreateRecipePageLocators.ingredient_weight, ingredient_amount)
        self.click(CreateRecipePageLocators.add_ingredient_button)

    @allure.step('Загрузить изображение')
    def upload_image(self):
        element = self.find_element(CreateRecipePageLocators.image_input)
        element.send_keys(IMAGE_PATH)

    @allure.step('Нажать на кнопку "Создать рецепт"')
    def click_create_recipe_button(self):
        self.click(CreateRecipePageLocators.create_recipe_button)
