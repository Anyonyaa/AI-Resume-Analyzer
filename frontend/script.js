const analyzeBtn = document.getElementById("analyzeBtn");
const resumeInput = document.getElementById("resume");
const jobDescription = document.getElementById("jobDescription");

const statusText = document.getElementById("status");
const score = document.getElementById("score");
const skillsList = document.getElementById("skillsList");
const suggestionsList = document.getElementById("suggestionsList");

const API_URL = "http://127.0.0.1:8000/analyze";

analyzeBtn.addEventListener("click", async function () {

    if (resumeInput.files.length === 0) {
        alert("Please select a resume.");
        return;
    }

    if (jobDescription.value.trim() === "") {
        alert("Please paste a job description.");
        return;
    }

    const formData = new FormData();

    formData.append("resume", resumeInput.files[0]);
    formData.append("job_description", jobDescription.value);

    analyzeBtn.disabled = true;
    statusText.textContent = "Analyzing resume...";

    score.textContent = "--";
    skillsList.innerHTML = "";
    suggestionsList.innerHTML = "";

    try {

        const response = await fetch(API_URL, {
            method: "POST",
            body: formData
        });

        if (!response.ok) {
            throw new Error("Backend returned status " + response.status);
        }

        const data = await response.json();

        console.log("SUCCESS:", data);

        score.textContent = data.ats_score + "%";

        data.skills.forEach(function (skill) {

            const li = document.createElement("li");

            li.textContent = skill;

            skillsList.appendChild(li);

        });

        data.suggestions.forEach(function (suggestion) {

            const li = document.createElement("li");

            li.textContent = suggestion;

            suggestionsList.appendChild(li);

        });

        statusText.textContent = "Analysis completed successfully!";

    } catch (error) {

        console.error(error);

        statusText.textContent = "Analysis failed.";

        alert("Something went wrong: " + error.message);

    } finally {

        analyzeBtn.disabled = false;

    }

});