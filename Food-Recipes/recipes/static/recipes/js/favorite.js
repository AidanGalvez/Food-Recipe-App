document.querySelectorAll(".favorite-form").forEach(toggle_like => {
        toggle_like.addEventListener("submit", async function (e) {
            e.preventDefault();

            const response = await fetch(toggle_like.action, {
                method: "POST",
                body: new FormData(toggle_like)
            });


            if (response.ok) {
                const data = await response.json();
                const button = toggle_like.querySelector("button");
                
                button.textContent = data.is_liked ? "❤" : "♡";

                if (!data.is_liked && window.location.pathname.includes("favorites")) {
                    toggle_like.closest(".col-12").remove();
                }

                const remainingRecipes = document.querySelectorAll(".recipe-card");
                
                if (remainingRecipes.length === 0) {
                    document.getElementById("noRecipes").style.display = "block";
                }
            }
        });
    });