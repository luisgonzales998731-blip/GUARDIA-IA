const form=document.querySelector("#assessment");
const qBox=document.querySelector("#questions");
const output=document.querySelector("#output");
let questions=[];

async function loadQuestions(){
  const res=await fetch("/api/domains");
  const domains=await res.json();
  // Keep question IDs and wording in sync with the backend catalog.
  const response=await fetch("/openapi.json");
  const spec=await response.json();
  // The backend exposes the question catalog through this static endpoint in MVP.
  const qres=await fetch("/static/questions.json");
  questions=await qres.json();
  qBox.innerHTML=questions.map(q=>`
    <div class="question">
      <p>${escapeHtml(q.question)}</p>
      <select name="${q.id}">
        <option value="unknown">No se sabe / no hay evidencia</option>
        <option value="yes">Sí, hay evidencia</option>
        <option value="partial">Parcialmente</option>
        <option value="no">No</option>
        <option value="not_applicable">No aplica (justificar)</option>
      </select>
    </div>`).join("");
}
function escapeHtml(s){return s.replace(/[&<>"']/g,c=>({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"}[c]));}
form.addEventListener("submit",async e=>{
  e.preventDefault();
  const answers={};
  qBox.querySelectorAll("select").forEach(s=>answers[s.name]=s.value);
  const payload={
    system_name:document.querySelector("#system_name").value,
    organization:document.querySelector("#organization").value||"No especificada",
    purpose:document.querySelector("#purpose").value,
    deployment_context:document.querySelector("#deployment_context").value,
    reviewer:"Revisión humana pendiente",answers
  };
  const res=await fetch("/api/assess",{method:"POST",headers:{"Content-Type":"application/json"},body:JSON.stringify(payload)});
  const data=await res.json();
  if(!res.ok){alert(data.detail||"No se pudo evaluar");return;}
  output.classList.remove("hidden");
  output.innerHTML=`<h2>Resultado orientativo</h2><div class="score">${data.indicative_risk_score}/100</div>
    <h3>Riesgo indicado: ${escapeHtml(data.indicative_risk_band)}</h3>
    <p class="muted">${escapeHtml(data.interpretation)}</p>
    <h3>Hallazgos y acciones</h3>
    ${data.results.map(r=>`<div class="risk"><b>${escapeHtml(r.severity.toUpperCase())} · ${escapeHtml(r.domain)}</b><p>${escapeHtml(r.question)}</p><p class="muted">Respuesta: ${escapeHtml(r.answer)}</p><p>${escapeHtml(r.recommendation)}</p></div>`).join("")}
    <h3>Próximos pasos</h3><ul>${data.next_steps.map(x=>`<li>${escapeHtml(x)}</li>`).join("")}</ul>
    <button id="download">Descargar informe JSON</button>`;
  document.querySelector("#download").onclick=()=>{const blob=new Blob([JSON.stringify(data,null,2)],{type:"application/json"});const a=document.createElement("a");a.href=URL.createObjectURL(blob);a.download="guardia-ia-informe.json";a.click();URL.revokeObjectURL(a.href);};
  output.scrollIntoView({behavior:"smooth"});
});
loadQuestions().catch(()=>qBox.textContent="No se pudo cargar el catálogo.");
