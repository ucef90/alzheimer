const state = {
  overview: null,
  schema: [],
  models: [],
  batchCsv: null,
  batchFilename: null,
  batchResultCsv: null,
  sampleRecord: {
    MMMONTH: 0.3615322431,
    MMSCORE: 0.6186277578,
    MMYEAR: 0.3592530652,
    PTEDUCAT: 0.0374314588,
    PTGENDER: -0.0339414333,
    PTHAND: 0.4067145529,
    PTMARRY: 0.0271220794,
    TOTSCORE: -0.7324689132,
    VISCODE2: "m18",
    VSBPDIA: -1.8072318661,
    VSBPSYS: 1.676201929,
    VSHEIGHT: -0.0000000000006046774642,
    VSPULSE: -1.0887995555,
    VSRESP: -0.127088747,
    VSTEMP: -1.6280698123,
    VSWEIGHT: -1.8862674694,
    BMI: -1.0490820034,
    BP_Ratio: 4.1148787768,
    Pulse_Pressure: 3.0154434021
  }
};

async function fetchJson(url, options = {}) {
  const response = await fetch(url, options);
  const payload = await response.json();
  if (!response.ok) {
    throw new Error(payload.error || "Erreur API");
  }
  return payload;
}

function metricCard(label, value, note) {
  return `
    <article class="metric-card">
      <div class="metric-label">${label}</div>
      <div class="metric-value">${value}</div>
      <div class="metric-note">${note}</div>
    </article>
  `;
}

function renderMetrics() {
  const { artifact, overview } = state.overview;
  const metrics = artifact.metrics;
  document.getElementById("metrics").innerHTML = [
    metricCard("Accuracy", Number(metrics.accuracy || 0).toFixed(3), "Performance globale sur le test"),
    metricCard("F1 Score", Number(metrics.f1_score || 0).toFixed(3), "Metrique principale de selection"),
    metricCard("ROC AUC", Number(metrics.roc_auc || 0).toFixed(3), "Separation des classes"),
    metricCard("Features", overview.x_train_shape[1], "Variables exploitees par le modele")
  ].join("");
  document.getElementById("active-model").textContent = `${artifact.name} | ${artifact.timestamp}`;
}

function renderOverview() {
  const overview = state.overview.overview;
  document.getElementById("dataset-overview").innerHTML = `
    <div class="data-grid">
      <div class="info-chip"><div class="info-chip__label">X_train</div><div class="info-chip__value">${overview.x_train_shape.join(" x ")}</div></div>
      <div class="info-chip"><div class="info-chip__label">X_test</div><div class="info-chip__value">${overview.x_test_shape.join(" x ")}</div></div>
      <div class="info-chip"><div class="info-chip__label">NaN train</div><div class="info-chip__value">${overview.missing_values_train}</div></div>
      <div class="info-chip"><div class="info-chip__label">NaN test</div><div class="info-chip__value">${overview.missing_values_test}</div></div>
    </div>
  `;

  const distribution = overview.y_test_distribution;
  const total = Object.values(distribution).reduce((acc, value) => acc + value, 0);
  document.getElementById("distribution").innerHTML = `
    <div class="bar-list">
      ${Object.entries(distribution)
        .map(([label, count]) => {
          const width = total ? (count / total) * 100 : 0;
          return `
            <div class="bar-item">
              <div class="bar-item__meta"><span>Classe ${label}</span><span>${count}</span></div>
              <div class="bar-track"><div class="bar-fill" style="width:${width}%"></div></div>
            </div>
          `;
        })
        .join("")}
    </div>
  `;

  document.getElementById("classification-report").textContent =
    state.overview.artifact.metrics.classification_report || "Aucun rapport disponible.";
}

function createInputField(feature) {
  const sampleValue = state.sampleRecord[feature];
  const inputType = typeof sampleValue === "string" ? "text" : "number";
  const inputValue = sampleValue ?? "";
  const step = inputType === "number" ? 'step="any"' : "";
  return `
    <div class="field">
      <label for="field-${feature}">${feature}</label>
      <input id="field-${feature}" name="${feature}" type="${inputType}" value="${inputValue}" ${step} />
    </div>
  `;
}

function renderForm() {
  document.getElementById("single-form").innerHTML = state.schema.map(createInputField).join("");
}

function toTable(rows) {
  if (!rows.length) {
    return "<p>Aucune ligne.</p>";
  }
  const columns = Object.keys(rows[0]);
  return `
    <table>
      <thead>
        <tr>${columns.map((column) => `<th>${column}</th>`).join("")}</tr>
      </thead>
      <tbody>
        ${rows
          .map(
            (row) => `<tr>${columns.map((column) => `<td>${row[column] ?? ""}</td>`).join("")}</tr>`
          )
          .join("")}
      </tbody>
    </table>
  `;
}

function renderRegistry() {
  const rows = state.models.map((model) => ({
    model: model.name,
    timestamp: model.timestamp,
    accuracy: Number(model.metrics.accuracy || 0).toFixed(3),
    f1_score: Number(model.metrics.f1_score || 0).toFixed(3),
    roc_auc: Number(model.metrics.roc_auc || 0).toFixed(3),
    metadata_path: model.metadata_path
  }));
  document.getElementById("registry-table").innerHTML = toTable(rows);
}

function switchTab(tabName) {
  document.querySelectorAll(".tab").forEach((tab) => {
    tab.classList.toggle("is-active", tab.dataset.tab === tabName);
  });
  document.querySelectorAll(".tab-panel").forEach((panel) => {
    panel.classList.toggle("is-active", panel.id === `${tabName}-panel`);
  });
}

function readSingleFormRecord() {
  const record = {};
  for (const feature of state.schema) {
    const field = document.getElementById(`field-${feature}`);
    const value = field.value;
    const sampleValue = state.sampleRecord[feature];
    record[feature] = typeof sampleValue === "string" ? value : Number(value);
  }
  return record;
}

async function submitSinglePrediction() {
  const resultBox = document.getElementById("single-result");
  resultBox.classList.remove("hidden");
  resultBox.textContent = "Calcul en cours...";
  try {
    const payload = await fetchJson("/api/predict", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ record: readSingleFormRecord() })
    });
    resultBox.innerHTML = toTable(payload.rows);
  } catch (error) {
    resultBox.textContent = error.message;
  }
}

async function submitBatchPrediction() {
  const statusLine = document.getElementById("batch-meta");
  const resultBox = document.getElementById("batch-result");
  const downloadButton = document.getElementById("download-results");

  if (!state.batchCsv) {
    statusLine.textContent = "Selectionne d'abord un fichier CSV.";
    return;
  }

  statusLine.textContent = `Traitement de ${state.batchFilename}...`;
  resultBox.classList.remove("hidden");
  try {
    const payload = await fetchJson("/api/predict-batch", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ csv_text: state.batchCsv })
    });
    statusLine.textContent = `${payload.rows.length} lignes predites.`;
    resultBox.innerHTML = toTable(payload.rows.slice(0, 20));
    state.batchResultCsv = payload.csv;
    downloadButton.classList.remove("hidden");
  } catch (error) {
    statusLine.textContent = error.message;
    resultBox.innerHTML = "";
  }
}

function wireEvents() {
  document.querySelectorAll(".tab").forEach((tab) => {
    tab.addEventListener("click", () => switchTab(tab.dataset.tab));
  });

  document.getElementById("single-submit").addEventListener("click", submitSinglePrediction);
  document.getElementById("batch-submit").addEventListener("click", submitBatchPrediction);
  document.getElementById("fill-template").addEventListener("click", () => {
    for (const feature of state.schema) {
      document.getElementById(`field-${feature}`).value = state.sampleRecord[feature] ?? "";
    }
  });

  document.getElementById("batch-file").addEventListener("change", async (event) => {
    const file = event.target.files[0];
    if (!file) {
      return;
    }
    state.batchFilename = file.name;
    state.batchCsv = await file.text();
    document.getElementById("batch-meta").textContent = `${file.name} charge.`;
  });

  document.getElementById("download-results").addEventListener("click", () => {
    const blob = new Blob([state.batchResultCsv], { type: "text/csv;charset=utf-8" });
    const url = URL.createObjectURL(blob);
    const link = document.createElement("a");
    link.href = url;
    link.download = "predictions.csv";
    link.click();
    URL.revokeObjectURL(url);
  });
}

async function bootstrap() {
  const [overviewPayload, schemaPayload, modelPayload] = await Promise.all([
    fetchJson("/api/overview"),
    fetchJson("/api/schema"),
    fetchJson("/api/models")
  ]);
  state.overview = overviewPayload;
  state.schema = schemaPayload.schema;
  state.models = modelPayload.models;

  renderMetrics();
  renderOverview();
  renderForm();
  renderRegistry();
  wireEvents();
}

bootstrap().catch((error) => {
  document.body.innerHTML = `<div class="page-shell"><article class="panel-card"><h2>Erreur de chargement</h2><p>${error.message}</p></article></div>`;
});
