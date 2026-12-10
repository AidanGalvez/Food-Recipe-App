from rest_framework import serializers
from .models import Recipe

class RecipeSerializer(serializers.ModelSerializer):
    image = serializers.ImageField(max_length=None, use_url=True)
    is_liked = serializers.SerializerMethodField()
    average_rating = serializers.FloatField(read_only=True)
    rating_count = serializers.IntegerField(read_only=True)
    rating_stars = serializers.CharField(read_only=True)

    class Meta:
        model = Recipe
        fields = [
            'id',
            'name',
            'ingredients',
            'instructions',
            'diet',
            'prep_time',
            'cook_time',
            'servings',
            'image',
            'is_liked',
            'average_rating',
            'rating_count',
            'rating_stars',
        ]

    def get_is_liked(self, obj):
        request = self.context.get('request')

        if request and request.user.is_authenticated:
            return obj.favorited_by.filter(
                user=request.user
            ).exists()

        return False