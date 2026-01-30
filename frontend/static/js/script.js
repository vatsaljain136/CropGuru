document.addEventListener('DOMContentLoaded', () => {
    // Select the form and the elements for displaying the result
    const form = document.getElementById('recommendation-form');
    const resultDiv = document.getElementById('prediction-result');
    const cropValue = document.getElementById('crop-value');
    const suggestionText = document.getElementById('suggestion-text');

    // Add an event listener for the form's 'submit' event
    form.addEventListener('submit', async (e) => {
        // Prevent the default form submission (which would reload the page)
        e.preventDefault();

        // Get the data from the form fields
        const formData = new FormData(form);
        const data = {
            n: formData.get('n'),
            p: formData.get('p'),
            k: formData.get('k'),
            ph: formData.get('ph'),
            temperature: formData.get('temperature'),
            humidity: formData.get('humidity'),
            rainfall: formData.get('rainfall')
        };

        // Show a temporary loading message
        resultDiv.classList.remove('hidden');
        cropValue.textContent = 'Analyzing...';
        suggestionText.textContent = 'Please wait while we process the data.';

        try {
            // Send the data to the backend '/predict' endpoint using the Fetch API
            const response = await fetch('/predict', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json'
                },
                body: JSON.stringify(data)
            });

            // Handle cases where the server returns an error
            if (!response.ok) {
                throw new Error(`Server error: ${response.status}`);
            }

            // Parse the JSON response from the server
            const result = await response.json();

            // Update the website with the received recommendation
            cropValue.textContent = result.recommendation;
            suggestionText.textContent = result.suggestion;

        } catch (error) {
            // Display an error message if the fetch fails
            cropValue.textContent = 'Error';
            suggestionText.textContent = 'Could not get a recommendation. Please check your inputs and try again.';
            console.error('Error fetching recommendation:', error);
        }
    });
});