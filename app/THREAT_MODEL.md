# Modelo inicial de amenazas

## Activos a proteger
- Integridad de las evaluaciones e informes.
- Disponibilidad de la aplicación.
- Privacidad de quienes usan la herramienta.
- Credibilidad y trazabilidad de los resultados.
- Secretos de despliegue y credenciales.

## Amenazas
- Envío de entradas malformadas o excesivamente grandes.
- Manipulación de respuestas para obtener una apariencia engañosa de seguridad.
- Exposición accidental de información sensible.
- Dependencias vulnerables o comprometidas.
- Uso no autorizado del sistema para probar terceros.
- Interpretación del puntaje como certificación.

## Controles iniciales
- Validación de entradas mediante Pydantic.
- Rechazo de campos inesperados e identificadores desconocidos.
- Sin almacenamiento de respuestas en esta versión.
- Avisos visibles de limitaciones y revisión humana.
- Pruebas automatizadas y permisos mínimos en CI.
- Revisión periódica de dependencias.

## Límites
Este modelo no es un análisis exhaustivo. Antes de producción se requiere modelado de amenazas específico, revisión externa, autenticación, protección contra abuso, observabilidad y un proceso de respuesta a incidentes.
