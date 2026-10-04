# Plan de construcción con Scrum Solo

Marco: Scrum Solo (Pagotto et al., 2016), adaptación de Scrum para un desarrollador.
Roles: Miller (desarrollador y dueño del producto), asesor (orientador),
microemprendimientos de M1 (grupo de validación). Sprints de 2 semanas.
Al cierre de cada sprint: revisión del incremento con el asesor y, cuando corresponda, con M1.

**Propuesta inicial, a ajustar con Miller y su asesor.** Las fechas asumen inicio el
lunes 5 de octubre de 2026 y evaluación en diciembre.

| Sprint | Fechas aprox. | Objetivo | Entregable |
|---|---|---|---|
| 0 | 5–9 oct | Arranque: repo, stack, CI, estructura de módulos, registro de métricas, configuración versionada | Esqueleto que responde "hola" por chat web con logs de tiempo y costo |
| 1 | 12–23 oct | Levantamiento con M1 y corpus M2 (en paralelo); catálogo y RAG de texto | Panel mínimo para cargar productos; agente responde con RAG sobre el catálogo |
| 2 | 26 oct–6 nov | Componente de visión: atributos desde fotos del catálogo y búsqueda por foto del cliente; interruptor on/off | Consultas con imagen resueltas en chat web |
| 3 | 9–20 nov | Panel sin código completo (precios, variantes, envío, horarios, tono) y bot de Telegram; selección de modelos con el subconjunto de desarrollo | PMV funcional completo |
| 4 | 23 nov–4 dic | Arnés de evaluación (5 corridas, visión on/off, exportación para calificar), prueba de carga, ajustes | Resultados D1 y D3 |
| 5 | 7–18 dic | Prueba de usabilidad con M1, juicio de expertos M3, ATAM; cierre | Resultados D2 y D4; insumos del Capítulo III y IV |

## Pila del producto inicial (priorizada)

1. Estructura del repositorio, configuración por archivos (modelo, temperatura, prompts, top-k).
2. Registro de métricas por respuesta (tiempos por etapa, tokens, costo en S/, modelo).
3. Modelo de datos: negocio, producto, variante, imagen, política, conversación, mensaje.
4. Ingesta del catálogo: fotos → atributos propuestos por IA → edición del dueño.
5. Índice de recuperación (texto con E5; imagen con CLIP) por negocio (multinegocio).
6. Motor conversacional con RAG y restricción a datos del catálogo.
7. Componente de visión para la foto del cliente + interruptor.
8. Canal chat web; canal Telegram.
9. Panel sin código: precios, variantes, envío, horarios, tono; vista previa del agente.
10. Arnés de evaluación del corpus y partición 20/80 estratificada.
11. Scripts de prueba de carga.
12. Exportación de resultados para el Capítulo IV.

## Stack (decidido el 3 de octubre de 2026)

Monolito modular en Python: FastAPI, Jinja2 + HTMX, PostgreSQL + pgvector, E5 y CLIP
locales, bot de Telegram con `httpx` (ver historial), configuración en YAML, Docker Compose en un VPS.
Comparación de opciones y motivo en `04_historial_decisiones.md`.
