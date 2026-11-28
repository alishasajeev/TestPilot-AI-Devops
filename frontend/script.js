
async function analyzeRequirement() {

    const requirement = document
        .getElementById("requirement")
        .value.trim();

    const errorMessage = document.getElementById("errorMessage");
    const results = document.getElementById("results");
    const button = document.getElementById("analyzeBtn");

    errorMessage.textContent = "";
    results.classList.add("hidden");

    if (!requirement) {
        errorMessage.textContent =
            "Please enter a software requirement.";
        return;
    }

    button.disabled = true;
    button.textContent = "Analysing...";

    try {

        const response = await fetch(
            "http://127.0.0.1:8000/analyze",
            {
                method: "POST",
                headers: {
                    "Content-Type": "application/json"
                },
                body: JSON.stringify({
                    requirement: requirement
                })
            }
        );

        const data = await response.json();

        if (!response.ok) {
            throw new Error(
                data.detail || "Unable to analyse requirement."
            );
        }

        displayAnalysis(data);

        results.classList.remove("hidden");

    } catch (error) {

        errorMessage.textContent = error.message;

    } finally {

        button.disabled = false;
        button.textContent = "Analyse Requirement";

    }
}


function displayAnalysis(data) {

    const analysis = data.analysis;

    displayTags("actions", analysis.identified_actions);
    displayTags("conditions", analysis.identified_conditions);
    displayTags("behaviours", analysis.expected_behaviours);

    document.getElementById("scenarioCount").textContent =
        `Total generated scenarios: ${data.total_scenarios}`;

    const container = document.getElementById("testScenarios");

    container.replaceChildren();

    data.test_scenarios.forEach(scenario => {

        const card = document.createElement("div");
        card.className = "test-card";

        const heading = document.createElement("h3");
        heading.textContent =
            `${scenario.test_id} - ${scenario.title}`;

        const type = document.createElement("span");
        type.className = "test-type";
        type.textContent = scenario.type;

        const description = document.createElement("p");
        description.textContent =
            `Description: ${scenario.description}`;

        const expected = document.createElement("p");
        expected.textContent =
            `Expected Result: ${scenario.expected_result}`;

        card.append(heading, type, description, expected);
        container.appendChild(card);

    });
}


function displayTags(elementId, items) {

    const container = document.getElementById(elementId);

    container.replaceChildren();

    if (!items.length) {
        const empty = document.createElement("span");
        empty.textContent = "None identified";
        container.appendChild(empty);
        return;
    }

    items.forEach(item => {

        const tag = document.createElement("span");
        tag.className = "tag";
        tag.textContent = item;

        container.appendChild(tag);

    });
}

async function uploadRequirementFile() {

    const fileInput = document.getElementById("requirementFile");
    const errorMessage = document.getElementById("uploadError");

    errorMessage.textContent = "";

    if (!fileInput.files.length) {
        errorMessage.textContent = "Please select a TXT file.";
        return;
    }

    const file = fileInput.files[0];

    if (!file.name.toLowerCase().endsWith(".txt")) {
        errorMessage.textContent = "Only TXT files are supported.";
        return;
    }

    const formData = new FormData();
    formData.append("file", file);

    try {

        const response = await fetch(
            "http://127.0.0.1:8000/analyze-file",
            {
                method: "POST",
                body: formData
            }
        );

        const data = await response.json();

        if (!response.ok) {
            throw new Error(
                data.detail || "Document analysis failed."
            );
        }

        displayAnalysis(data);

        document.getElementById("results")
            .classList.remove("hidden");

    } catch (error) {

        errorMessage.textContent = error.message;

    }
}
