# Proyecto: PMV de la tesis de Miller Obispo (UNI, FIIS)

Este repositorio contiene el **producto mínimo viable (PMV) funcional** de la tesis de bachiller
"Diseño y validación de una plataforma para la creación de agentes conversacionales de ventas
personalizados con capacidades multimodales para microemprendimientos en redes sociales".
Autor: Miller Joaquin Obispo Velasquez. Periodo de ejecución: octubre a diciembre de 2026.
Idioma de trabajo: español (Perú). Responde y documenta en español.

El contexto completo está en `docs/contexto/`. Léelo cuando la tarea lo requiera:
- `docs/contexto/01_tesis_resumen.md`: problema, objetivos, artefacto y decisiones de la tesis.
- `docs/contexto/02_requisitos_pmv.md`: alcance del PMV, indicadores, fórmulas, criterios y protocolo de evaluación. **Fuente de verdad para lo que el PMV debe medir.**
- `docs/contexto/03_plan_scrum_solo.md`: marco de trabajo, sprints y pila del producto inicial.
- `docs/contexto/04_historial_decisiones.md`: por qué se decidió cada cosa (observaciones del profesor, etc.).
- `docs/contexto/05_estado_actual.md`: **qué está hecho, pendientes y siguiente sprint. Leerlo al empezar una sesión.**
- `docs/tesis/main.tex` (LaTeX de la tesis), `docs/tesis/tesis.md` (versión markdown reversible), `docs/tesis/tesis_vista_previa.pdf`.

## Qué es el PMV (alcance cerrado)

1. **Panel web sin código** para el microemprendedor: registra su catálogo a partir de fotos
   (la IA propone nombre, categoría, color, talla y atributos; el dueño corrige), y configura
   precios, políticas de envío, horarios y tono de comunicación.
2. **Agente conversacional** que responde consultas de **preventa** (disponibilidad,
   características, precio, recomendación) con **RAG sobre el catálogo** e **interpreta las
   imágenes** que envía el cliente (foto de referencia → productos parecidos del catálogo).
3. **Canales de prueba**: chat web y bot de Telegram. Entorno controlado.

**Fuera de alcance** (no implementar salvo pedido explícito): WhatsApp Business API en
producción, pagos, cierre de ventas, posventa, logística, facturación, clientes finales reales,
ajuste fino (fine-tuning) de modelos.

## Requisitos técnicos que salen de la tesis (no negociables)

- **Medición incorporada desde el inicio**: registrar por cada respuesta el tiempo total
  (recepción → envío, con desglose: análisis de imagen, recuperación, generación), tokens de
  entrada/salida, costo estimado en S/ y modelo/versión usados. Esto alimenta D1.3 y D1.5.
- **Interruptor del componente de visión** (activado/desactivado) por configuración, para medir
  la ganancia multimodal D3.3 sobre las mismas consultas.
- **Configuración reproducible**: versión exacta del modelo, temperatura, instrucciones (prompts)
  y parámetros de recuperación versionados en archivos; nada "hardcodeado" en el código.
- **Arnés de evaluación** (scripts) que ejecute el subconjunto de evaluación del corpus,
  **5 ejecuciones por consulta**, y reporte media y desviación estándar.
- **Partición del corpus**: 20 % desarrollo / 80 % evaluación, estratificada por tipo de consulta
  (conserva la proporción de consultas con imagen). La evaluación final se corre una sola vez.
- **Prueba de carga** con conversaciones simultáneas para D1.4 (capacidad).
- **Modularidad**: motor conversacional, componente de visión, recuperación y canales como
  módulos con interfaces claras, intercambiables de proveedor (lo mide D1.2, acoplamiento).
- **Datos personales**: corpus anonimizado (Ley N.º 29733). No subir datos reales al repositorio.
- **Bajo costo**: la solución debe ser asequible para una microempresa (criterio D1.5).

## Modelos candidatos (decisión final en la fase 2 con el subconjunto de desarrollo)

- Generación y visión: modelos multimodales vigentes de Google y OpenAI (vía API): Gemini 3.5
  Flash-Lite y GPT-6 Luna. GPT-4o se descartó porque OpenAI lo retira el 14 de enero de 2027.
- Embeddings de texto: multilingual-E5. Embeddings de imagen/texto: CLIP.
- Elegir por tiempo de respuesta, costo por conversación y consultas resueltas (D1 y D3).
- Antes de fijar versiones o precios, verificar la documentación vigente del proveedor.

## Forma de trabajo

- Marco: **Scrum Solo** (sprints de 2 semanas). Miller = desarrollador y dueño del producto;
  asesor = orientador; microemprendimientos de M1 = grupo de validación.
- Antes de implementar algo grande, proponer un plan corto y esperar confirmación.
- Mantener `docs/` al día: cada decisión de arquitectura relevante va a
  `docs/contexto/04_historial_decisiones.md` (alimenta el Capítulo III de la tesis).
- Pruebas automatizadas para la lógica de recuperación, el arnés de evaluación y los cálculos de
  indicadores (las fórmulas están en `02_requisitos_pmv.md`; no inventar otras).
- Commits pequeños y descriptivos, en español.

## Si se edita la tesis (`docs/tesis/main.tex`)

- Todo dato, definición, tabla o figura debe estar citado (APA 7); artículos con DOI.
- Las fórmulas de indicadores salen de fuentes publicadas; no inventarlas.
- Tablas y figuras en APA 7 (numeración consecutiva, título en cursiva en línea aparte, "Nota.").
- El texto debe leerse como versión final: sin notas de borrador ni "se cambió X".
- El Capítulo IV en adelante está comentado con `\iffalse`, salvo las referencias (el Capítulo III
  describe el desarrollo; su sección 3.1.1 espera las entrevistas a M1).
- Las imágenes van en `docs/tesis/figuras/`; compilar dentro de `docs/tesis/`.
- Usar "PMV" (producto mínimo viable), nunca "MVP", dentro de la tesis.
- Compilar con `pdflatex -interaction=nonstopmode main.tex` (3 pasadas).
- Para revisar redacción, convertir con `docs/herramientas/tex2md.py` y volver con `md2tex.py`
  (la ida y vuelta es exacta).

## Observaciones del profesor

- "Diseñar **y validar**…" en el título, el problema y el objetivo general: confirmado por Miller
  y aplicado el 25 de octubre de 2026 (EP2).
