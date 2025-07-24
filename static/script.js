document.addEventListener('DOMContentLoaded', () => {
    const urlFieldsContainer = document.getElementById('urlFields');

    function addUrlInput() {
        const div = document.createElement('div');
        div.className = 'urlFieldsContainer';

        const input = document.createElement('input');
        input.type = 'text';
        input.name = 'url';
        input.className = 'url-input';
        input.placeholder = 'YouTube URL';
        input.addEventListener('input', handleInput);

        div.appendChild(input);

        const loader = document.createElement('div');
        loader.className = 'loader';

        div.appendChild(loader);

        urlFieldsContainer.appendChild(div);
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

    const expectedUids = [];

    // Detecter le clic sur le bouton "Convertir"
    document.querySelector('form').addEventListener('submit', async (e) => {
        e.preventDefault();

        const form = e.target;
        const submitButton = form.querySelector('button[type="submit"]');
        const urlFields = form.querySelectorAll('.urlFieldsContainer');
        
        // Désactiver le bouton
        submitButton.disabled = true;
        submitButton.textContent = 'Conversion en cours...';

        // Nettoyer tous les loaders déjà présents
        urlFields.forEach(container => {
            const loaderSlot = container.querySelector('.loader');
            loaderSlot.innerHTML = '';
        });

        // Ajouter un loader-component à chaque champ rempli
        urlFields.forEach((container, index) => {
            const input = container.querySelector('input');
            const loaderSlot = container.querySelector('.loader');
            
            if (input.value.trim().startsWith("https://")) {
                const uid = crypto.randomUUID();
                input.setAttribute('data-uid', uid);
                expectedUids.push(uid);

                const loader = document.createElement('loader-component');
                loaderSlot.innerHTML = '';
                loaderSlot.appendChild(loader);

                // Ajoute l'UID dans un champ caché pour l'envoyer au server
                const hidden = document.createElement('input');
                hidden.type = 'hidden';
                hidden.name = 'uids';
                hidden.value = uid;
                form.appendChild(hidden);
            }
        });

        // Lancer la requête POST manuellement
        const formData = new FormData(form);
        await fetch('/', {
            method: 'POST',
            body: formData
        });
    });

    // Ecoute des progressions
    const handleUids = new Set();

    const eventSource = new EventSource('/progress');
    eventSource.onmessage = (event) => {

        const data = event.data;
        const [uid, status] = data.includes(':') ? data.split(":") : [data, 'success'];
        const loader = document.querySelector(`[data-uid="${uid}"]`)?.nextElementSibling;

        if (!loader) return;

        loader.innerHTML = '';
        
        if (status === "error") {
            const error = document.createElement('error-indicator');
            loader.appendChild(error);
        } else {
            const success = document.createElement('success-indicator');
            loader.appendChild(success);
        }

        handleUids.add(uid);

        // Quand tous les champs ont été traités
        if (expectedUids.length && expectedUids.every(uid => handleUids.has(uid))) {
            const allContainers = Array.from(document.querySelectorAll('.urlFieldsContainer'));

            // Garder le premier champ et supprimer les autres
            const first = allContainers[0];
            first.querySelector('input').value = '';
            first.querySelector('.loader').innerHTML = '';
            first.querySelector('input').removeAttribute('data-uid');

            // Supprimer les autres champs
            for (let i = 1; i < allContainers.length; i++) {
                allContainers[i].remove();
            }

            // Réactiver le bouton de soumission
            const submitButton = document.querySelector('form button[type="submit"]');
            submitButton.disabled = false;
            submitButton.textContent = 'Convertir';

            // Réinitialiser les listes pour la prochaine conversion
            expectedUids.length = 0;
            handleUids.clear();
        }
    }
});
