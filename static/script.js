const deleteForms = document.querySelectorAll('.delete-form');

deleteForms.forEach(function (form) {
    form.addEventListener('submit', function (event) {
        const confirmed = confirm('Czy na pewno chcesz usunąć tę aplikację?');

        if (!confirmed) {
            event.preventDefault();
        }
    });

});