# GUARDIA IA — Global AI Risk & Assurance

Proyecto abierto para documentar, evaluar y reducir riesgos asociados al diseño, adquisición y uso de sistemas de inteligencia artificial.

## Estado
Prototipo técnico 0.2. Ofrece una autoevaluación basada en controles declarados y genera informes JSON. **No es una certificación, auditoría independiente, detector universal ni garantía de seguridad.**

## Funciones actuales
- Catálogo inicial de 12 dominios y 15 controles.
- API FastAPI para consultar dominios, preguntas y ejecutar evaluaciones.
- Interfaz web en español.
- Informe JSON descargable.
- Pruebas automatizadas y GitHub Actions.
- Docker para ejecución reproducible.

## Ejecutar localmente
Requiere Python 3.11 o superior.

```bash
python -m venv .venv
# Linux/macOS
source .venv/bin/activate
# Windows PowerShell
# .venv\\Scripts\\Activate.ps1
pip install -r requirements.txt
uvicorn app.main:app --reload
```

Abrir http://127.0.0.1:8000. Documentación: http://127.0.0.1:8000/docs.

## Pruebas
```bash
pytest -q
```

## Docker
```bash
docker compose up --build
```

## Seguridad
- No subir secretos ni datos personales reales.
- Evaluar solo sistemas propios o con autorización explícita.
- No conectar este prototipo a sistemas críticos.
- Mantener revisión humana en decisiones de alto impacto.
- Documentar evidencia, incertidumbre, alcance y limitaciones.

Consulta `ROADMAP.md`, `THREAT_MODEL.md`, `GOVERNANCE.md`, `SECURITY.md` y `docs/ARCHITECTURE.md`.
