class SuccessIndicator extends HTMLElement {

    constructor() {
        super();
        this.attachShadow({ mode: 'open' });

        this.initialized = fetch("/static/components/success-indicator/success-indicator.html").then(async (response) => {
            let htmlContent = await response.text();
            let templateContent = new DOMParser().parseFromString(htmlContent, "text/html").querySelector("template").content;
            this.shadowRoot.appendChild(templateContent.cloneNode(true));

            this.setupLogic();
        });
    }

    setupLogic() {}
}

customElements.define('success-indicator', SuccessIndicator);