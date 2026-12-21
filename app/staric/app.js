const form = document.querySelector("#assessment");
const qBox = document.querySelector("#questions");
const output = document.querySelector("#output");

function escapeHtml(value) {
  return String(value).replace(/[&<>"']/g, c => ({
    "&":"&amp;", "<":"&lt;", ">":"&gt;", '"':"&quot;", "'":"&#39;"
  }[c]));
}

async function loadQuestions() {
  const response = await fetch("/api/questions");
  if (!response.ok) throw new Error("No se pudo consultar el catálogo");
  const data = await response.json();
  const questions = data.questions || [];
  qBox.innerHTML = questions.map(q => `
    <div class="question">
      <p>${escapeHtml(q.question)}</p>
      <select name="${escapeHtml(q.id)}" aria-label="${escapeHtml(q.question)}">
        <option value="unknown">No se sabe / no hay evidencia</option>
        <option value="yes">Sí, hay evidencia</option>
        <option value="partial">Parcialmente</option>
        <option value="no">No</option>
        <option value="not_applicable">No aplica (justificar)</option>
      </select>
    </div>`).join("");
}

form.addEventListener("submit", async event => {
  event.preventDefault();
  const button = form.querySelector('button[type="submit"]');
  button.disabled = true;
  button.textContent = "Evaluando…";
  const answers = {};
  qBox.querySelectorAll("select").forEach(select => answers[select.name] = select.value);
  const payload = {
    system_name: document.querySelector("#system_name").value,
    organization: document.querySelector("#organization").value || "No especificada",
    purpose: document.querySelector("#purpose").value,
    deployment_context: document.querySelector("#deployment_context").value,
    reviewer: "Revisión humana pendiente",
    answers
  };

  try {
    const response = await fetch("/api/assess", {
      method: "POST",
      headers: {"Content-Type":"application/json"},
      body: JSON.stringify(payload)
    });
    const data = await response.json();
    if (!response.ok) throw new Error(data.detail || "No se pudo evaluar");
    output.classList.remove("hidden");
    output.innerHTML = `
      <h2>Resultado orientativo</h2>
      <div class="score">${data.indicative_risk_score}/100</div>
      <h3>Riesgo indicado: ${escapeHtml(data.indicative_risk_band)}</h3>
      <p class="muted">Cobertura de respuestas: ${data.answer_coverage_percent}% (${data.controls_assessed}/${data.controls_total})</p>
      <p class="muted">${escapeHtml(data.interpretation)}</p>
      <h3>Hallazgos y acciones</h3>
      ${data.results.map(item => `
        <div class="risk">
          <b>${escapeHtml(item.severity.toUpperCase())} · ${escapeHtml(item.domain)}</b>
          <p>${escapeHtml(item.question)}</p>
          <p class="muted">Respuesta: ${escapeHtml(item.answer)}</p>
          <p>${escapeHtml(item.recommendation)}</p>
        </div>`).join("")}
      <h3>Próximos pasos</h3>
      <ul>${data.next_steps.map(step => `<li>${escapeHtml(step)}</li>`).join("")}</ul>
      <button id="download" type="button">Descargar informe JSON</button>`;
    document.querySelector("#download").addEventListener("click", () => {
      const blob = new Blob([JSON.stringify(data, null, 2)], {type:"application/json"});
      const url = URL.createObjectURL(blob);
      const anchor = document.createElement("a");
      anchor.href = url;
      anchor.download = "guardia-ia-informe.json";
      anchor.click();
      URL.revokeObjectURL(url);
    });
    output.scrollIntoView({behavior:"smooth"});
  } catch (error) {
    alert(error.message || "Error de conexión con GUARDIA IA");
  } finally {
    button.disabled = false;
    button.textContent = "Evaluar riesgos";
  }
});

loadQuestions().catch(() => {
  qBox.textContent = "No se pudo cargar el catálogo. Comprueba que la API esté funcionando.";
});
