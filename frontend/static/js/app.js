
// FIDÉLIAI - FRONTEND APPLICATION

// 1. NAVIGATION

const navLinks = document.querySelectorAll(".nav-link");
const pages = document.querySelectorAll(".page");
const pageTitle = document.getElementById("pageTitle");

const titles = {
    dashboard: "Dashboard",
    prediction: "Prédiction",
    "data-drift": "Data Drift",
    "prediction-drift": "Prediction Drift",
    performance: "Performance"
};


function showPage(pageId) {
    pages.forEach(page => {
        page.classList.toggle("active", page.id === pageId);
    });

    navLinks.forEach(link => {
        link.classList.toggle(
            "active",
            link.dataset.page === pageId
        );
    });

    pageTitle.textContent = titles[pageId] || "Dashboard";

    document.getElementById("sidebar").classList.remove("open");

    window.scrollTo({
        top: 0,
        behavior: "smooth"
    });
}


navLinks.forEach(link => {
    link.addEventListener("click", () => {
        showPage(link.dataset.page);
    });
});


// Boutons permettant d'accéder aux pages

document.querySelectorAll("[data-go]").forEach(button => {
    button.addEventListener("click", () => {
        showPage(button.dataset.go);
    });
});


// Menu mobile

// MENU MOBILE

const sidebar = document.getElementById("sidebar");
const menuToggle = document.getElementById("menuToggle");

menuToggle.addEventListener("click", () => {

    const isOpen = sidebar.classList.toggle("open");

    menuToggle.textContent = isOpen ? "☰" : "☰";

    menuToggle.setAttribute(
        "aria-label",
        isOpen ? "Fermer le menu" : "Ouvrir le menu"
    );

});

// Fermer le menu en cliquant à l'extérieur
document.addEventListener("click", (event) => {

    if (
        sidebar.classList.contains("open") &&
        !sidebar.contains(event.target) &&
        !menuToggle.contains(event.target)
    ) {
        sidebar.classList.remove("open");
        menuToggle.textContent = "☰";
        menuToggle.setAttribute("aria-label", "Ouvrir le menu");
    }

});


// 2. VÉRIFICATION DE L'API

async function checkAPI() {
    const status = document.getElementById("apiStatus");

    try {
        const response = await fetch("/api");

        if (!response.ok) {
            throw new Error("API indisponible");
        }

        status.innerHTML = `
            <span class="status-dot"></span>
            API connectée
        `;

        status.classList.remove("offline");

    } catch (error) {
        status.innerHTML = `
            <span class="status-dot"></span>
            API indisponible
        `;

        status.classList.add("offline");

        console.error("Erreur API :", error);
    }
}

checkAPI();


// 3. FORMULAIRE DE PRÉDICTION

const predictionForm = document.getElementById("predictionForm");

const predictButton = document.getElementById("predictButton");

const resultCard = document.getElementById("predictionResult");

const errorMessage = document.getElementById("predictionError");


predictionForm.addEventListener("submit", async (event) => {

    event.preventDefault();

    // Masquer les anciens résultats
    resultCard.classList.add("hidden");
    errorMessage.classList.add("hidden");

    predictButton.disabled = true;
    predictButton.textContent = "Analyse en cours...";

    try {

        // Récupérer les données du formulaire
        const formData = new FormData(predictionForm);

        const customer = Object.fromEntries(formData.entries());

        // Conversion des champs numériques
        customer.SeniorCitizen = Number(customer.SeniorCitizen);
        customer.tenure = Number(customer.tenure);
        customer.MonthlyCharges = Number(customer.MonthlyCharges);
        customer.TotalCharges = Number(customer.TotalCharges);


        // Envoyer les données à FastAPI
        const response = await fetch("/predict", {
            method: "POST",

            headers: {
                "Content-Type": "application/json"
            },

            body: JSON.stringify(customer)
        });


        const result = await response.json();

        if (!response.ok) {
            throw new Error(
                result.detail || "Erreur lors de la prédiction."
            );
        }


        // Afficher le résultat
        displayPrediction(result);

    } catch (error) {

        errorMessage.textContent = error.message;
        errorMessage.classList.remove("hidden");

        console.error("Erreur prédiction :", error);

    } finally {

        predictButton.disabled = false;
        predictButton.textContent = "Analyser le client →";

    }

});


// 4. AFFICHAGE DU RÉSULTAT

function displayPrediction(result) {

    const isChurn = result.churn === 1;

    const probability = Number(result.churn_probability);

    const percentage = (probability * 100).toFixed(2);


    // Titre et description
    document.getElementById("resultTitle").textContent =
        isChurn
            ? "Risque de départ détecté"
            : "Client susceptible de rester fidèle";


    document.getElementById("resultDescription").textContent =
        isChurn
            ? "Le modèle identifie ce client comme susceptible de quitter l'entreprise. Une action de fidélisation peut être envisagée."
            : "Le modèle ne classe pas ce client comme susceptible de quitter l'entreprise.";


    // Badge
    const badge = document.getElementById("resultBadge");

    badge.textContent = result.churn_label;

    badge.className = isChurn
        ? "result-badge danger"
        : "result-badge";


    // Probabilité
    document.getElementById("probabilityValue").textContent =
        percentage + "%";


    const bar = document.getElementById("probabilityBar");

    bar.style.width = percentage + "%";

    bar.classList.toggle("danger", isChurn);


    // Niveau de risque renvoyé par le backend
    document.getElementById("riskValue").textContent =
        result.risk;


    // Style du résultat
    resultCard.classList.toggle("danger", isChurn);

    resultCard.classList.remove("hidden");

    // Afficher le résultat à l'écran
    resultCard.scrollIntoView({
        behavior: "smooth",
        block: "center"
    });

}
