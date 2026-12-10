from django.contrib.auth.decorators import login_required
from django.views.decorators.http import require_POST
from django.core.paginator import Paginator
from django.http import JsonResponse
from django.shortcuts import render
from recipes.models import Recipe
from .models import Favorite
from .utils import set_liked_status

# Create your views here.

@login_required
def favorites_view(request, diet=None):
    recipes = Recipe.objects.filter(
        favorited_by__user=request.user
    )
    recipe_name = request.GET.get('recipe_name', '')

    if recipe_name:
        recipes = recipes.filter(name__icontains=recipe_name)

    if diet:
        recipes = recipes.filter(diet__iexact=diet)

    paginator = Paginator(recipes, 12)
    page_number = request.GET.get('page')
    recipes = paginator.get_page(page_number)
    
    recipes = set_liked_status(recipes, request.user)

    context = {
        'recipes': recipes,
        'diet_choices': Recipe.DIET_CHOICES,
        'selected_diet': '',
        'recipe_name': recipe_name,
        'selected_diet': diet or '',
        'is_favorites': True,
    }

    return render(request, 'recipes/recipe_list.html', context)

@login_required
@require_POST
def toggle_favorite(request, recipe_id):
    recipe = Recipe.objects.get(id=recipe_id)

    favorite, created = Favorite.objects.get_or_create(
        user=request.user,
        recipe=recipe
    )

    if not created:
        favorite.delete()

    return JsonResponse({'is_liked': created})



