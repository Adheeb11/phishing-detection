const form = document.getElementById("analyze-form");
const emailInput = document.getElementById("email-input");
const analyzeBtn = document.getElementById("analyze-btn");
const clearBtn = document.getElementById("clear-btn");
const results = document.getElementById("results");
const errorMsg = document.getElementById("error-msg");

const statusBadge = document.getElementById("status-badge");
const riskPill = document.getElementById("risk-pill");
const riskScore = document.getElementById("risk-score");
const urlCount = document.getElementById("url-count");
const keywordCount = document.getElementById("keyword-count");
const urlList = document.getElementById("url-list");
const keywordList = document.getElementById("keyword-list");
const recommendation = document.getElementById("recommendation");

function showError(message) {
  errorMsg.textContent = message;
  errorMsg.classList.add("visible");
}

function hideError() {
  errorMsg.textContent = "";
  errorMsg.classList.remove("visible");
}

function renderTags(container, items, className, emptyText) {
  container.innerHTML = "";

  if (!items.length) {
    const note = document.createElement("p");
    note.className = "empty-note";
    note.textContent = emptyText;
    container.appendChild(note);
    return;
  }

  items.forEach((item) => {
    const tag = document.createElement("span");
    tag.className = `tag ${className || ""}`.trim();
    tag.textContent = item;
    container.appendChild(tag);
  });
}

function showResults(data) {
  const isPhishing = data.status === "PHISHING";

  statusBadge.textContent = isPhishing ? "⚠ PHISHING" : "✓ SAFE";
  statusBadge.className = `status-badge ${isPhishing ? "phishing" : "safe"}`;

  riskPill.textContent = data.risk_level;
  riskPill.className = `risk-pill ${data.risk_level}`;

  riskScore.textContent = data.risk_score;
  urlCount.textContent = data.urls.length;
  keywordCount.textContent = data.keywords.length;

  renderTags(urlList, data.urls, "url", "No URLs detected.");
  renderTags(keywordList, data.keywords, "", "No suspicious keywords found.");

  if (data.recommendation) {
    recommendation.textContent = data.recommendation;
    recommendation.style.display = "block";
  } else {
    recommendation.style.display = "none";
  }

  results.classList.add("visible");
}

form.addEventListener("submit", async (event) => {
  event.preventDefault();
  hideError();

  const email = emailInput.value.trim();
  if (!email) {
    showError("Please paste some email content to analyze.");
    return;
  }

  analyzeBtn.disabled = true;
  analyzeBtn.textContent = "Analyzing…";

  try {
    const response = await fetch("/api/analyze", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ email }),
    });

    const data = await response.json();

    if (!response.ok) {
      showError(data.error || "Analysis failed. Please try again.");
      return;
    }

    showResults(data);
  } catch {
    showError("Could not reach the server. Is the app running?");
  } finally {
    analyzeBtn.disabled = false;
    analyzeBtn.textContent = "Analyze Email";
  }
});

clearBtn.addEventListener("click", () => {
  emailInput.value = "";
  results.classList.remove("visible");
  hideError();
  emailInput.focus();
});
