document.addEventListener("DOMContentLoaded", function () {
    const recipeContainer = document.getElementById("recipeContainer");
    
    window.filterDiet = function (diet) {
        if (!recipeContainer) return;

        const recipeName = document.querySelector('input[name="recipe_name"]').value;
        const isFavorites = recipeContainer.dataset.isFavorites === "true";
        let url;

        if (diet === "") {
            url = isFavorites ? recipeContainer.dataset.favoritesUrl
                : recipeContainer.dataset.indexUrl;
        } else {
            url = isFavorites ? recipeContainer.dataset.favoritesDietUrl
                : recipeContainer.dataset.dietUrl;

            url = url.replace("DIET_PLACEHOLDER",encodeURIComponent(diet));
        }

        if (recipeName) {
            url += "?recipe_name=" + encodeURIComponent(recipeName);
        }
        
        window.location.href = url;
    };
});
