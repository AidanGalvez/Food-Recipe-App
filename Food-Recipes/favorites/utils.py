def set_liked_status(recipes, user):
    for recipe in recipes:
        recipe.is_liked = False

        if user.is_authenticated:
            recipe.is_liked = recipe.favorited_by.filter(
                user=user
            ).exists()

    return recipes