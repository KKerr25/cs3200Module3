from django.shortcuts import render, get_object_or_404
from .models import Recipe
from django.http import HttpResponseRedirect
from django.urls import reverse

# Create your views here.
def index(request):
    recipes = Recipe.objects.all()
    for recipe in recipes:
        recipe.ingredients = recipe.ingredients.split(',')
    return render(request, 'recipe/index.html', {'recipes': recipes})


def recipe_list(request):
    recipes = Recipe.objects.all()
    for recipe in recipes:
        recipe.ingredients = recipe.ingredients.split(',')
    return render(request, 'recipe/recipe_list.html', {'recipes': recipes})

def recipe_detail(request, recipe_name):
    recipe = get_object_or_404(Recipe, title__iexact=recipe_name.strip())
    recipe.ingredients = recipe.ingredients.split(',')
    return render(request, 'recipe/recipe_detail.html', {'recipe': recipe})

def category_filter(request, category):
    filtered_recipes = Recipe.objects.filter(category__iexact=category)
    return render(request, 'recipe/category.html', {
        'recipes': filtered_recipes,
        'category': category,
    })

def redirect_home(request):
    return HttpResponseRedirect(reverse('index'))