document.addEventListener('DOMContentLoaded', () => {
    const urlFieldsContainer = document.getElementById('urlFields');

    function addUrlInput() {
        const input = document.createElement('input');
        input.type = 'text';
        input.name = 'url';
        input.className = 'url-input';
        input.required = true;

        input.addEventListener('input', handleInput);
        urlFieldsContainer.appendChild(input);
    }

    function handleInput(e) {
        const input = e.target;
        const value = input.value.trim();

        if (value.startsWith('https://')) {
            const inputs = Array.from(document.querySelectorAll('.url-input'));
            const lastInput = inputs[inputs.length - 1];

            if (input === lastInput) {
                addUrlInput();
            }
        }
    }

    // Attache au premier champ
    document.querySelector('.url-input').addEventListener('input', handleInput);
});
