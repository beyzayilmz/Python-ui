// This file contains the JavaScript code for the application, handling client-side interactions and dynamic content updates.

document.addEventListener("DOMContentLoaded", function() {
    // Initialize event listeners and dynamic content here

    const mealCards = document.querySelectorAll('.meal-card');
    mealCards.forEach(card => {
        card.addEventListener('click', function() {
            // Handle meal card click event
            const mealId = this.dataset.mealId;
            fetchMealDetails(mealId);
        });
    });
});

function fetchMealDetails(mealId) {
    fetch(`/api/meals/${mealId}`)
        .then(response => response.json())
        .then(data => {
            // Update the UI with meal details
            displayMealDetails(data);
        })
        .catch(error => {
            console.error('Error fetching meal details:', error);
        });
}

function displayMealDetails(meal) {
    const detailsContainer = document.getElementById('meal-details');
    detailsContainer.innerHTML = `
        <h2>${meal.name}</h2>
        <p>Calories: ${meal.kcal}</p>
        <p>Ingredients: ${meal.ingredients.join(', ')}</p>
    `;
}