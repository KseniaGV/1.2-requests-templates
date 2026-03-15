from django.http import HttpResponse, Http404
from django.shortcuts import render

DATA = {
    'omlet': {
        'яйца, шт': 2,
        'молоко, л': 0.1,
        'соль, ч.л.': 0.5,
    },
    'pasta': {
        'макароны, г': 0.3,
        'сыр, г': 0.05,
    },
    'buter': {
        'хлеб, ломтик': 1,
        'колбаса, ломтик': 1,
        'сыр, ломтик': 1,
        'помидор, ломтик': 1,
    },
    # можете добавить свои рецепты ;)
}

# Напишите ваш обработчик. Используйте DATA как источник данных
# Результат - render(request, 'calculator/index.html', context)
# В качестве контекста должен быть передан словарь с рецептом:
# context = {
#   'recipe': {
#     'ингредиент1': количество1,
#     'ингредиент2': количество2,
#   }
# }
def dish_view(request, dish):
    # Проверяем, есть ли запрошенное блюдо в DATA
    if dish not in DATA:
        raise Http404("Рецепт не найден")

    recipe = DATA[dish]

    # Получаем параметр servings (по умолчанию 1)
    servings = request.GET.get('servings', 1)
    try:
        servings = int(servings)
        if servings < 1:
            servings = 1
    except (ValueError, TypeError):
        servings = 1

    # Масштабируем ингредиенты
    scaled_recipe = {}
    for ingredient, amount in recipe.items():
        scaled_recipe[ingredient] = amount * servings

    # Формируем контекст строго по заданию
    context = {
        'recipe': scaled_recipe,
    }

    return render(request, 'calculator/dish.html', context)
