const API_URL = "http://127.0.0.1:8000";

const jobsContainer = document.getElementById("jobs");
const statusElement = document.getElementById("status");
const refreshButton = document.getElementById("refresh-btn");

async function loadJobs() {
    statusElement.textContent = "Loading jobs...";
    jobsContainer.innerHTML = "";

    try {
        const response = await fetch(`${API_URL}/jobs?limit=50`);

        if (!response.ok) {
            throw new Error("Failed to load jobs.");
        }

        const jobs = await response.json();

        if (jobs.length === 0) {
            statusElement.textContent = "No jobs available.";
            return;
        }

        statusElement.textContent = `${jobs.length} jobs`;

        jobs.forEach((job) => {
            const article = document.createElement("article");
            article.className = "job";

            article.innerHTML = `
                <h2>${escapeHtml(job.title)}</h2>
                <div class="company">${escapeHtml(job.company)}</div>
                <div class="meta">${escapeHtml(job.location || "Remote")}</div>
                <a href="${job.job_url}" target="_blank" rel="noopener noreferrer">
                    View job
                </a>
            `;

            jobsContainer.appendChild(article);
        });
    } catch (error) {
        statusElement.textContent = error.message;
    }
}

function escapeHtml(value) {
    const div = document.createElement("div");
    div.textContent = value;
    return div.innerHTML;
}

refreshButton.addEventListener("click", loadJobs);

loadJobs();