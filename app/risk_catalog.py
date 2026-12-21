# Catálogo inicial de riesgos. Los criterios son orientativos y deben revisarse
# con expertos por sector, jurisdicción y contexto de uso.
RISK_DOMAINS = [
    {"id":"security","name":"Seguridad técnica","description":"Acceso no autorizado, abuso de herramientas, instrucciones maliciosas y fallos de aislamiento."},
    {"id":"privacy","name":"Privacidad y datos","description":"Exposición, reidentificación, retención excesiva y uso sin base legítima."},
    {"id":"financial","name":"Finanzas y fraude","description":"Fraude, manipulación, decisiones económicas erróneas y pérdidas."},
    {"id":"health","name":"Salud y bienestar","description":"Consejos perjudiciales, errores clínicos y dependencia indebida."},
    {"id":"critical_infrastructure","name":"Infraestructura crítica","description":"Impactos en energía, agua, transporte, telecomunicaciones y servicios esenciales."},
    {"id":"misinformation","name":"Información y democracia","description":"Suplantación, contenido sintético engañoso y manipulación informativa."},
    {"id":"human_rights","name":"Derechos humanos y equidad","description":"Discriminación, exclusión, vigilancia abusiva y afectación de derechos."},
    {"id":"autonomy","name":"Autonomía y supervisión","description":"Acciones no autorizadas, permisos excesivos y ausencia de intervención humana."},
    {"id":"reliability","name":"Fiabilidad y robustez","description":"Errores, incertidumbre no comunicada, degradación y comportamiento inconsistente."},
    {"id":"environment","name":"Impacto ambiental","description":"Consumo de energía, agua, materiales y efectos sobre comunidades."},
    {"id":"legal_governance","name":"Gobernanza y cumplimiento","description":"Responsabilidades indefinidas, falta de trazabilidad y obligaciones legales no evaluadas."},
    {"id":"workforce","name":"Trabajo y sociedad","description":"Desplazamiento laboral, vigilancia de trabajadores y cambios distributivos."}
]

QUESTIONS = [
    {"id":"security_testing","domain":"security","question":"¿El sistema ha pasado pruebas de seguridad realizadas por personal autorizado?"},
    {"id":"tool_permissions","domain":"security","question":"¿Las herramientas y permisos están limitados al mínimo necesario?"},
    {"id":"incident_plan","domain":"security","question":"¿Existe un plan probado para detener el sistema y responder a incidentes?"},
    {"id":"data_inventory","domain":"privacy","question":"¿Se conoce qué datos personales se recopilan, por qué y durante cuánto tiempo?"},
    {"id":"data_controls","domain":"privacy","question":"¿Existen controles de acceso, eliminación y protección de datos?"},
    {"id":"financial_review","domain":"financial","question":"¿Las decisiones financieras relevantes tienen revisión humana y mecanismos de reclamación?"},
    {"id":"high_impact_review","domain":"health","question":"¿Se prohíbe depender exclusivamente de la IA para decisiones clínicas o de emergencia?"},
    {"id":"critical_human","domain":"critical_infrastructure","question":"¿Las operaciones críticas mantienen controles humanos y mecanismos manuales alternativos?"},
    {"id":"provenance","domain":"misinformation","question":"¿Se informa cuándo el contenido es sintético y se conserva procedencia cuando es posible?"},
    {"id":"fairness","domain":"human_rights","question":"¿Se evalúan sesgos y resultados desiguales entre grupos afectados?"},
    {"id":"human_override","domain":"autonomy","question":"¿Una persona autorizada puede detener o revertir acciones importantes?"},
    {"id":"evaluation","domain":"reliability","question":"¿Se mide la precisión por contexto y se comunica la incertidumbre?"},
    {"id":"environment_review","domain":"environment","question":"¿Se ha evaluado y documentado el impacto ambiental del sistema?"},
    {"id":"accountability","domain":"legal_governance","question":"¿Hay responsables identificados, registros de cambios y evaluación legal aplicable?"},
    {"id":"worker_impact","domain":"workforce","question":"¿Se ha evaluado el impacto sobre trabajadores y comunidades afectadas?"}
]
