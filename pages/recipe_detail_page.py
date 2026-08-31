import allure

from locators.create_recipe_page_locators import CreateRecipePageLocators
from pages.base_page import BasePage


class RecipeDetailPage(BasePage):

    @allure.step('Получить название созданного рецепта')
    def get_recipe_name(self):
        return self.get_text(CreateRecipePageLocators.recipe_name)
