from faker import Faker


def generation_user_data():
    fake = Faker()
    return {
        'first_name': fake.first_name(),
        'last_name': fake.last_name(),
        'username': fake.user_name(),
        'email': fake.email(),
        'password': fake.password(),
    }


def generation_recipe_data():
    return {
        'name': 'Тестовый рецепт',
        'cooking_time': '30',
        'tag': 0,
        'description': 'Описание тестового рецепта',
        'ingredient': 'кар',
        'ingredient_amount': '100',
    }
