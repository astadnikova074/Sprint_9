import allure

from helpers import generation_recipe_data
from pages.create_recipe_page import CreateRecipePage
from pages.main_page import MainPage
from pages.recipe_detail_page import RecipeDetailPage


@allure.feature('Создание рецепта')
class TestCreateRecipe:
    @allure.title('Создание рецепта')
    def test_create_recipe(self, login_user):
        data = generation_recipe_data()
        main_page = MainPage(login_user)
        main_page.wait_main_page_header()
        main_page.click_create_recipe_link()
        create_recipe_page = CreateRecipePage(login_user)
        create_recipe_page.input_name(data['name'])
        create_recipe_page.select_tag(data['tag'])
        create_recipe_page.add_ingredient(data['ingredient'], data['ingredient_amount'])
        create_recipe_page.input_cooking_time(data['cooking_time'])
        create_recipe_page.input_description(data['description'])
        create_recipe_page.upload_image()
        create_recipe_page.click_create_recipe_button()
        detail_page = RecipeDetailPage(login_user)
        assert detail_page.get_recipe_name() == data['name']
