document.addEventListener("DOMContentLoaded", function () {
    const forms = document.querySelectorAll("form[action*='/delete']");

    forms.forEach(function (form) {
        form.addEventListener("submit", function (event) {
            const ok = confirm("Are you sure you want to delete this ride?");
            if (!ok) {
                event.preventDefault();
            }
        });
    });
});
