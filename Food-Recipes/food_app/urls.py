"""
URL configuration for food_app project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.1/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import include, path
from django.conf.urls.static import static
from django.conf import settings

from rest_framework.routers import SimpleRouter
from recipes import views as recipeViews
from recipes.views import RecipeViewSet

from django.contrib.auth import views as auth_views
from users import views as user_views
from favorites import views as favorite_views

router = SimpleRouter()
router.register('recipes', RecipeViewSet, basename='recipe')

urlpatterns = [

    path('admin/', admin.site.urls),

    path('', recipeViews.index, name='index'),
    path('recipes', recipeViews.index, name='recipes'),
    path('recipes/diet/<str:diet>/', recipeViews.index, name='diet_recipes'),
    path('recipes/<int:recipe_id>/', recipeViews.recipe_detail, name='recipe_detail'),
    path('recipes/new', recipeViews.recipe_form, name='recipe_form'),
    path('recipes/delete/<int:recipe_id>/', recipeViews.delete_recipe, name='confirm_delete'),
    path('recipes/edit/<int:recipe_id>/', recipeViews.recipe_form, name='recipe_form'),
    path('recipes/download/<int:recipe_id>/', recipeViews.download_recipe, name='download_recipe'),
    path('rate/<int:recipe_id>/', recipeViews.rate_recipe, name='rate_recipe'),
    path('<int:recipe_id>/toggle/', favorite_views.toggle_favorite, name='toggle_favorite'),
    path('favorites/', favorite_views.favorites_view, name='favorites'),
    path('favorites/diet/<str:diet>/', favorite_views.favorites_view, name='favorites_diet'),
    path('login/', auth_views.LoginView.as_view(template_name='users/login.html'), name='login'),
    path('logout/', auth_views.LogoutView.as_view(template_name='users/logout.html'), name='logout'),
    path('register/', user_views.register, name='register'),
    path('profile/', user_views.profilepage, name='profile'),
    path('profile/edit/', user_views.edit_profile, name='edit_profile'),
    path('api/', include(router.urls)),
]

urlpatterns += static(
    settings.MEDIA_URL,
    document_root=settings.MEDIA_ROOT
)