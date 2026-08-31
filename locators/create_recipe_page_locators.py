from selenium.webdriver.common.by import By


class CreateRecipePageLocators:
    name_field = [By.XPATH, ".//div[@class='styles_input__2Dg_j']//input[@class='styles_inputField__3eqTj']"]
    cooking_time_field = [By.XPATH, ".//div[@class='styles_cookingTime__2vRcp']//input[@class='styles_inputField__3eqTj']"]
    description_field = [By.XPATH, ".//textarea"]
    ingredient_field = [By.XPATH, ".//label[@class='styles_inputLabel__u_wTn']/input[@class='styles_inputField__3eqTj styles_ingredientsInput__1zzql']"]
    ingredient_dropdown_items = [By.XPATH, ".//div[@class='styles_container__3ukwm']/div"]
    ingredient_weight = [By.XPATH, ".//label[@class='styles_inputLabel__u_wTn']/input[@class='styles_inputField__3eqTj styles_ingredientsAmountValue__2matT']"]
    add_ingredient_button = [By.XPATH, ".//div[text()='Добавить ингредиент']"]
    tag_buttons = [By.XPATH, ".//div[@class='styles_checkbox-container__1vy_E']/button"]
    image_input = [By.XPATH, ".//input[@type='file']"]
    create_recipe_button = [By.XPATH, ".//button[text()='Создать рецепт']"]
    recipe_name = [By.XPATH, ".//h1[@class='styles_single-card__title__2QMPq']"]
