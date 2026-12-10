from django.db import models
from django.conf import settings
from django.core.validators import MinValueValidator, MaxValueValidator
from django.db.models import Avg

# Create your models here.

class Recipe(models.Model):

    def __str__(self):
        return self.name

    def total_time(self):
        return self.prep_time + self.cook_time

    DIET_CHOICES = [
        ("", "All Recipes"),
        ("none", "No Diet"),
        ("vegetarian", "Vegetarian"),
        ("vegan", "Vegan"),
        ("keto", "Keto"),
        ("gluten_free", "Gluten Free"),
        ("dairy_free", "Dairy Free"),
        ("high_protein", "High Protein"),
        ("low_carb", "Low Carb"),
    ]

    image = models.ImageField(upload_to='images/recipes/', default = "images/recipes/defaultImg.jpg")
    name = models.CharField(max_length=200)
    ingredients = models.TextField()
    instructions = models.TextField()
    diet = models.CharField(max_length=50, choices=DIET_CHOICES, default='none')
    prep_time = models.PositiveIntegerField(help_text= "Preparation time in minutes")
    cook_time = models.PositiveIntegerField(help_text= "Cook time in minutes")
    servings = models.PositiveIntegerField()

    @property
    def average_rating(self):
        result = self.ratings.aggregate(average=Avg('rating'))
        return result['average'] or 0

    @property
    def rating_count(self):
        return self.ratings.count()

    @property
    def rating_stars(self):
        return '★' * round(self.average_rating) + '☆' * (5 - round(self.average_rating))


class Rating(models.Model):

    def __str__(self):
            return f"{self.user.username} rated {self.recipe.name}: {self.rating}/5"
    
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='ratings')
    recipe = models.ForeignKey(Recipe,on_delete=models.CASCADE,related_name='ratings')
    rating = models.PositiveSmallIntegerField(validators = [MinValueValidator(1), MaxValueValidator(5)])
    
    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=['user', 'recipe'],
                name='unique_user_recipe_rating'
            )]

   