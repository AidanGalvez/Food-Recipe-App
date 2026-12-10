const ratingForm = document.getElementById("ratingForm");
    if (ratingForm) {
        ratingForm.querySelectorAll('input[name="rating"]').forEach(input => {
            input.addEventListener("change", async function () {

                const response = await fetch(ratingForm.action, {
                    method: "POST",
                    body: new FormData(ratingForm)
                });

                const data = await response.text();

                if (response.ok) {
                    document.getElementById("ratingMessage").textContent = "Your rating: " + data + "/5";
                }
            });

        });
    }