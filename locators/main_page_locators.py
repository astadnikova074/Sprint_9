from selenium.webdriver.common.by import By


class MainPageLocators:
    recipe_cards = [By.XPATH, ".//div[@class='style_card__1Le2w']"]
    login_link = [By.XPATH, ".//a[text()='Войти']"]
    registration_link = [By.XPATH, ".//a[text()='Создать аккаунт']"]
    create_recipe_link = [By.XPATH, ".//a[text()='Создать рецепт']"]
    logout_link = [By.XPATH, ".//a[text()='Выход']"]
