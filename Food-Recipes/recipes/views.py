from pathlib import Path
from django.conf import settings
from django.shortcuts import redirect, render
from django.contrib.auth.decorators import login_required
from favorites.utils import set_liked_status
from django.views.decorators.http import require_POST
from .models import Recipe, Rating
from django.core.paginator import Paginator
from rest_framework import viewsets
from .serializers import RecipeSerializer
from .forms import RecipeForm
from django.template import loader
import pdfkit
from django.http import HttpResponse

def index(request, diet=None):
    recipes = Recipe.objects.all()
    recipe_name = request.GET.get('recipe_name', '')

    if recipe_name:
        recipes = recipes.filter(name__icontains=recipe_name)

    if diet:
        recipes = recipes.filter(diet__iexact=diet)

    paginator = Paginator(recipes, 12)
    page_number = request.GET.get('page')
    recipes = paginator.get_page(page_number)
    recipes = set_liked_status(recipes, request.user)

    return render(request, 'recipes/recipe_list.html', {
        'recipes': recipes,
        'recipe_name': recipe_name,
        'diet_choices': Recipe.DIET_CHOICES,
        'selected_diet': diet or ''
    })

def recipe_detail(request, recipe_id):
    recipe = Recipe.objects.get(id=recipe_id)
    recipe = set_liked_status([recipe], request.user)[0]
    user_rating = None

    if request.user.is_authenticated:
        user_rating = Rating.objects.filter(
            recipe=recipe,
            user=request.user
        ).first()

    return render(request, 'recipes/recipe_detail.html', {
        'recipe': recipe,
        'user_rating': user_rating
    })

@login_required
@require_POST
def rate_recipe(request, recipe_id):
    recipe = Recipe.objects.get(id=recipe_id)
    rating_value = request.POST.get('rating')

    rating_value = int(rating_value)

    rating, created = Rating.objects.update_or_create(
        user=request.user,
        recipe=recipe,
        defaults={'rating': rating_value}
    )

    return HttpResponse(rating.rating)
    
@login_required
def recipe_form(request, recipe_id=None):
    if not request.user.is_staff:
        return redirect("/")

    if recipe_id:
        recipe = Recipe.objects.get(id=recipe_id)
    else:
        recipe = None

    if request.method == "POST":
        form = RecipeForm(request.POST, request.FILES, instance=recipe)
        if form.is_valid():
            form.save()
            return redirect("/")
    else:
        form = RecipeForm(instance=recipe)

    return render(request, 'recipes/recipe_form.html', {'form': form})

@login_required
def delete_recipe(request, recipe_id):
    if not request.user.is_staff:
        return redirect("/")
    
    recipe = Recipe.objects.get(id=recipe_id)

    if request.method == "POST":
        recipe.delete()
        return redirect("/")
    
    return render(request, 'recipes/confirm_delete.html', {'recipe': recipe})

def download_recipe(request, recipe_id):
    recipe = Recipe.objects.get(id=recipe_id)
    template = loader.get_template("recipes/recipe_pdf.html")
    html = template.render({'recipe': recipe})
    options = {
        "page-size": "Letter",
        "encoding": "UTF-8"
    }

    pdf = pdfkit.from_string(html, False, options)
    response = HttpResponse(pdf, content_type='application/pdf')
    response['Content-Disposition'] = (f'attachment; filename="{recipe.name}_Recipe.pdf"')
    return response


class RecipeViewSet(viewsets.ReadOnlyModelViewSet):
    serializer_class = RecipeSerializer

    def get_queryset(self):
        recipes = Recipe.objects.all()

        diet = self.request.query_params.get('diet')
        recipe_name = self.request.query_params.get('recipe_name')
        favorites_only = self.request.query_params.get('favorites_only')

        if favorites_only == 'true' and self.request.user.is_authenticated:
            recipes = recipes.filter(favorited_by__user=self.request.user)

        if diet:
            recipes = recipes.filter(diet__iexact=diet)

        if recipe_name:
            recipes = recipes.filter(name__icontains=recipe_name)

        return recipes.distinct()
