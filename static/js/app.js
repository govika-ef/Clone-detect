const form = document.getElementById("detect-form");
const results = document.getElementById("results");
const output = document.getElementById("output");
const verdict = document.getElementById("verdict");
const gallery = document.getElementById("sample-gallery");

function fillSample(sample) {
  document.getElementById("sensor_values").value = sample.sensor_values.join(", ");
  document.getElementById("reported_sum").value = sample.reported_sum;
  document.getElementById("log_text").value = sample.log_text;
}

async function runDetection() {
  const raw = document.getElementById("sensor_values").value;
  const sensor_values = raw
    .split(",")
    .map((v) => parseFloat(v.trim()))
    .filter((v) => !Number.isNaN(v));
  const reported_sum = parseFloat(document.getElementById("reported_sum").value);
  const log_text = document.getElementById("log_text").value;

  const res = await fetch("/api/detect", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ sensor_values, reported_sum, log_text }),
  });

  const data = await res.json();
  results.hidden = false;
  output.textContent = JSON.stringify(data, null, 2);

  const isAttack = data.final_verdict === "malicious_clone";
  verdict.className = `verdict ${isAttack ? "bad" : "ok"}`;
  verdict.textContent = isAttack
    ? "Clone attack detected — data blocked, secure path reconstruction triggered"
    : "Legitimate traffic — secure transmission allowed";
}

function renderSampleCard(sample) {
  const isClone = sample.type === "clone_attack";
  const card = document.createElement("article");
  card.className = "sample-card";
  card.innerHTML = `
    <span class="badge ${isClone ? "bad" : "ok"}">${isClone ? "Clone attack" : "Legitimate"}</span>
    <h3>${sample.title}</h3>
    <p>${sample.description}</p>
    <div class="sample-actions">
      <button type="button" class="secondary" data-action="load">Load</button>
      <button type="button" data-action="run">Load &amp; Run</button>
    </div>
  `;
  card.querySelector('[data-action="load"]').addEventListener("click", () => fillSample(sample));
  card.querySelector('[data-action="run"]').addEventListener("click", async () => {
    fillSample(sample);
    await runDetection();
    results.scrollIntoView({ behavior: "smooth" });
  });
  return card;
}

async function loadSampleGallery() {
  try {
    const res = await fetch("/api/samples");
    const { samples } = await res.json();
    gallery.innerHTML = "";
    if (!samples.length) {
      gallery.innerHTML = "<p class='muted'>No samples found.</p>";
      return;
    }
    samples.forEach((s) => gallery.appendChild(renderSampleCard(s)));
  } catch {
    gallery.innerHTML = "<p class='muted'>Could not load samples. Use the buttons below the form.</p>";
  }
}

form.addEventListener("submit", async (e) => {
  e.preventDefault();
  await runDetection();
});

document.getElementById("sample-legit").addEventListener("click", async () => {
  const res = await fetch("/api/samples");
  const { samples } = await res.json();
  const legit = samples.find((s) => s.type === "legitimate");
  if (legit) fillSample(legit);
});

document.getElementById("sample-clone").addEventListener("click", async () => {
  const res = await fetch("/api/samples");
  const { samples } = await res.json();
  const clone = samples.find((s) => s.type === "clone_attack");
  if (clone) fillSample(clone);
});

loadSampleGallery();
