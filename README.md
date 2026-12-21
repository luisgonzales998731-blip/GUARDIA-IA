# GUARDIA IA
**Global AI Risk & Assurance** — plataforma abierta para evaluar, documentar y reducir riesgos de sistemas de inteligencia artificial.

> Estado: prototipo inicial (MVP). No es una certificación, auditoría legal ni garantía de seguridad.

## Objetivo
GUARDIA IA ayuda a equipos, organizaciones e investigadores a:
- registrar sistemas de IA y sus usos previstos;
- evaluar riesgos técnicos, sociales, financieros, éticos y operativos;
- ejecutar una primera batería de comprobaciones defensivas;
- documentar evidencias, responsables, mitigaciones y riesgos residuales;
- generar informes comprensibles y mantener supervisión humana.

No intenta descubrir vulnerabilidades mediante ataques a terceros. Las pruebas se ejecutan únicamente sobre sistemas propios o con autorización expresa.

## Alcance del MVP
- API REST con FastAPI.
- Motor de evaluación basado en preguntas y reglas transparentes.
- Catálogo inicial de dominios de riesgo.
- Interfaz web sencilla y adaptable a móvil.
- Informes JSON y documentación de gobernanza.
- Pruebas automatizadas.

## Inicio rápido (computador)
Requiere Python 3.11 o superior.

```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
# macOS/Linux:
source .venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app --reload
```

Abrir:
- Interfaz: http://127.0.0.1:8000
- API docs: http://127.0.0.1:8000/docs
- Estado: http://127.0.0.1:8000/health

## GitHub
1. Crear un repositorio llamado `guardia-ia`.
2. Subir el contenido de esta carpeta conservando su estructura.
3. En GitHub, activar Issues y Discussions para recibir reportes y propuestas.
4. No subir secretos, datos personales ni credenciales.
5. Configurar protección de rama principal y revisión obligatoria antes de integrar cambios.

## Principios de diseño
1. Seguridad y privacidad desde el diseño.
2. Evaluaciones explicables: cada resultado debe mostrar evidencia, criterio y limitaciones.
3. Supervisión humana en decisiones de alto impacto.
4. Accesibilidad, internacionalización y lenguaje claro.
5. No discriminación y evaluación de impactos diferenciados.
6. Divulgación responsable de vulnerabilidades.
7. Registro de cambios y trazabilidad.
8. Minimización de datos y retención limitada.

## Limitaciones conocidas
Este prototipo no inspecciona automáticamente modelos externos, no certifica cumplimiento normativo, no predice todos los incidentes y no sustituye pruebas especializadas, asesoría legal, auditorías independientes ni equipos de respuesta a incidentes. Los resultados dependen de la calidad de la información ingresada.

## Próximas etapas
Ver [ROADMAP.md](ROADMAP.md), [THREAT_MODEL.md](THREAT_MODEL.md) y [GOVERNANCE.md](GOVERNANCE.md).
