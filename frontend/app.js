const btn = document.getElementById("analyze-btn");
const textarea = document.getElementById("transcript");
const errorBanner = document.getElementById("error-banner");
const resultsSection = document.getElementById("results");

btn.addEventListener("click", async () => {
    const transcript = textarea.value.trim();
    if (!transcript) {
        showError("Please paste a transcript before analyzing.");
        return;
    }

    setLoading(true);
    hideError();
    hideResults();

    try {
        const res = await fetch("/analyze", {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify({ transcript }),
        });

        const data = await res.json();

        if (!res.ok) {
            showError(data.error || "Something went wrong. Please try again.");
            return;
        }

        renderResults(data);
    } catch {
        showError("Network error — could not reach the server.");
    } finally {
        setLoading(false);
    }
});

function renderResults(data) {
    document.getElementById("summary").textContent = data.summary ?? "—";

    const prob = typeof data.win_probability === "number"
        ? Math.min(100, Math.max(0, data.win_probability))
        : null;

    const bar = document.getElementById("prob-bar");
    const label = document.getElementById("prob-label");

    if (prob !== null) {
        bar.style.width = prob + "%";
        bar.style.background = probColor(prob);
        label.textContent = prob + "%";
        label.style.color = probColor(prob);
    } else {
        bar.style.width = "0%";
        label.textContent = "N/A";
    }

    renderList("pain-points", data.pain_points);
    renderList("objections", data.objections);

    document.getElementById("next-action").textContent = data.next_action ?? "—";

    renderSentiment("sentiment-rep", data.sentiment?.rep);
    renderSentiment("sentiment-customer", data.sentiment?.customer);

    resultsSection.classList.remove("hidden");
}

function renderList(id, items) {
    const el = document.getElementById(id);
    el.innerHTML = "";
    const list = Array.isArray(items) && items.length ? items : ["None identified"];
    list.forEach(item => {
        const li = document.createElement("li");
        li.textContent = item;
        el.appendChild(li);
    });
}

function renderSentiment(id, value) {
    const el = document.getElementById(id);
    const v = (value ?? "neutral").toLowerCase();
    el.textContent = v;
    el.className = "sentiment-badge badge-" + (["positive", "neutral", "negative"].includes(v) ? v : "neutral");
}

function probColor(prob) {
    if (prob >= 70) return "#2e7d32";
    if (prob >= 40) return "#f57f17";
    return "#b71c1c";
}

function setLoading(on) {
    btn.disabled = on;
    btn.textContent = on ? "Analyzing…" : "Analyze Transcript";
}

function showError(msg) { errorBanner.textContent = msg; errorBanner.classList.remove("hidden"); }
function hideError() { errorBanner.classList.add("hidden"); }
function hideResults() { resultsSection.classList.add("hidden"); }
