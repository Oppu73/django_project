document.addEventListener("DOMContentLoaded", function () {
    const form = document.getElementById("bus-form");
    if (!form) return;

    form.addEventListener("submit", function (event) {
        const fields = form.querySelectorAll("input[required]");
        for (const field of fields) {
            if (!field.value.trim()) {
                event.preventDefault();
                field.focus();
                alert("Please fill in every field.");
                return;
            }
        }
    });
});
