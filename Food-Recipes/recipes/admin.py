from django.contrib import admin
from .models import Recipe, Rating

# Register your models here.

admin.site.register(Recipe)
admin.site.register(Rating)