
console.log("SolveSphere is ready!");
// Hide Loading Screen After Page Loads
window.addEventListener("load", function () {
    const loader = document.getElementById("loader");

    loader.style.opacity = "0";

    setTimeout(function () {
        loader.style.display = "none";
    }, 500);
});
// Search Reported Problems
document.addEventListener("DOMContentLoaded", function () {

    const searchInput = document.getElementById("problemSearch");
    const searchButton = document.querySelector(".search-container button");
    const clearButton = document.getElementById("clearSearch");

    const problemCards = document.querySelectorAll(".problem-card");
    const noResults = document.getElementById("noResults");

    if (!searchInput || !searchButton || !clearButton) {
    return;
}

    function searchProblems() {

        const searchText = searchInput.value.toLowerCase().trim();

        let visibleCount = 0;

problemCards.forEach(function (card) {

    const cardText = card.textContent.toLowerCase();

    if (cardText.includes(searchText)) {
        card.style.display = "";
        visibleCount++;
    } else {
        card.style.display = "none";
    }

});

noResults.style.display = visibleCount === 0 ? "block" : "none";
    }

    searchButton.addEventListener("click", searchProblems);
    clearButton.addEventListener("click", function () {
    searchInput.value = "";
    searchProblems();
});

    searchInput.addEventListener("keydown", function (event) {
        if (event.key === "Enter") {
            searchProblems();
        }
    });

});

// Reset dependent location fields
document.addEventListener("DOMContentLoaded", function () {

    const stateInput = document.getElementById("state");
    const districtInput = document.getElementById("district");
    const talukaInput = document.getElementById("taluka");
    const cityInput = document.getElementById("city");

    if (!stateInput || !districtInput || !talukaInput || !cityInput) {
        return;
    }

    stateInput.addEventListener("change", function () {
        districtInput.value = "";
        talukaInput.value = "";
        cityInput.value = "";
    });

    districtInput.addEventListener("change", function () {
        talukaInput.value = "";
        cityInput.value = "";
    });

    talukaInput.addEventListener("change", function () {
        cityInput.value = "";
    });

});

// Allow only numbers in PIN Code
document.addEventListener("DOMContentLoaded", function () {

    const pincodeInput = document.getElementById("pincode");

    if (!pincodeInput) {
        return;
    }

    pincodeInput.addEventListener("input", function () {
        this.value = this.value.replace(/[^0-9]/g, "").slice(0, 6);
    });

});