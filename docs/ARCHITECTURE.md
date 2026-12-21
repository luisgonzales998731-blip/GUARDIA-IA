# Arquitectura actual

- **Interfaz:** HTML, CSS y JavaScript servido por FastAPI.
- **API:** FastAPI con endpoints de salud, dominios, preguntas y evaluación.
- **Validación:** modelos Pydantic.
- **Motor:** puntuación indicativa basada en respuestas declaradas.
- **Pruebas:** pytest y FastAPI TestClient.
- **CI:** GitHub Actions ejecuta las pruebas en cada push y pull request.

## Flujo
1. La interfaz consulta `/api/questions`.
2. La persona responsable responde controles.
3. `/api/assess` valida el esquema y los identificadores.
4. El motor genera hallazgos y un informe JSON.
5. Una persona revisa evidencia y decide acciones.

No existe todavía conexión con modelos externos, escaneo automático de redes, inteligencia de amenazas en vivo, almacenamiento persistente ni autenticación.
