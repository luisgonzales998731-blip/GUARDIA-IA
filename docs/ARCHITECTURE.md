# Arquitectura inicial

```text
Navegador móvil/escritorio
        |
        v
Interfaz web estática
        |
        v
API FastAPI ---- Catálogo de riesgos
        |                |
        v                v
Motor de evaluación -> Resultado explicable
                         |
                         v
                  Informe JSON local
```

La versión inicial no requiere cuenta ni almacena evaluaciones en servidor. El navegador recibe el resultado y permite descargar un JSON. Antes de incorporar persistencia se debe diseñar autenticación, autorización, cifrado, retención y eliminación.
