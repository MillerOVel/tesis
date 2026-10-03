# Historial de decisiones

Registrar aquí cada decisión relevante (fecha, decisión, motivo, fuente). Sirve para redactar
el Capítulo III de la tesis.

## Antes de la construcción (septiembre–octubre de 2026)

- **Estado del arte:** 24 estudios en 6 líneas; matriz comparativa con columnas adaptadas de
  Li et al. (2025); limitación declarada: no se siguió PRISMA (trabajo futuro).
- **Primer avance (nota 13).** Observaciones del profesor:
  - "Para una tesina se exige un producto mínimo viable funcional" → el prototipo navegable
    no funcional se reemplazó por un **PMV funcional** en entorno controlado.
  - "Variable de estudio" → **"Artefacto tecnológico"**; Tabla 1 se llama "Operacionalización y
    evaluación del artefacto tecnológico"; D4 = "Evaluación del artefacto".
  - Incluir temporalidad en población y muestra → octubre a diciembre de 2026.
  - "Diseñar y validar" en problema, objetivo y título → **pendiente de confirmar**.
- **Observaciones hechas a compañeros que también aplicaban** (aplicadas el 3 de octubre):
  criterios con valores de la literatura; tamaño del corpus con Cochran; número de expertos con
  Lynn; unidades de análisis; respuesta de referencia y kappa; reproducibilidad con LLM
  (5 corridas, configuración fija); expertos no evalúan funcionamiento; modelos candidatos;
  partición 20/80; componentes sustentados en Gao et al. (2021, 2023); fila "Propuesta" de la
  matriz convertida en párrafo; APA 7 en tablas y figuras.
- **Marco de desarrollo:** Scrum Solo en lugar de Scrum (proyecto individual) o XP (prácticas
  de pareja).
- **Canales del PMV:** chat web y Telegram; WhatsApp queda fuera (verificación de Meta y
  clientes reales).

## Proyecto del curso de Gestión de Proyectos (relacionado, no es la tesis)

El grupo del curso (Fretel, Huamán, Obispo, Obregón, Pimentel) presenta la misma idea como
emprendimiento "Vende" (formato FEPI). Allí el agente además entrega al vendedor una ficha del
cliente listo para comprar. Esa función **no** está en el alcance de la tesis; puede añadirse
al PMV solo si Miller lo pide.

## Durante la construcción

(Agregar entradas: fecha — decisión — motivo — evidencia.)

- **2026-10-03 — Stack del PMV: monolito modular en Python (opción A).**
  - *Decisión:* FastAPI; panel con plantillas Jinja2 + HTMX; PostgreSQL con pgvector para
    catálogo, vectores de texto e imagen; multilingual-E5 y CLIP ejecutados localmente
    (`sentence-transformers` / `open_clip`); bot de Telegram con `python-telegram-bot`;
    configuración (modelo, temperatura, prompts, top-k, precios por token) en YAML
    versionados; despliegue con Docker Compose (aplicación + Postgres) en un VPS de ~4 GB.
    Motor conversacional, visión, recuperación, canales y métricas como paquetes con
    interfaces explícitas y adaptadores por proveedor (Gemini, GPT-4o), sin LangChain ni
    LlamaIndex, para controlar el registro de tiempos por etapa, tokens y costo.
  - *Alternativas descartadas:* (B) Next.js + Supabase + embeddings por API: menor costo de
    infraestructura, pero no permite ejecutar E5/CLIP y separa el arnés de evaluación en otro
    lenguaje; (C) microservicios en Docker Compose: mayor desacoplamiento físico, pero excesivo
    para un desarrollador en 10 semanas y añade latencia de red (D1.3).
  - *Motivo:* menor riesgo de calendario; coincide con los modelos candidatos de la tesis;
    arnés, partición, prueba de carga e indicadores en el mismo lenguaje; costo de
    infraestructura bajo (US$0–10/mes, verificar al contratar). La modularidad (D1.2) se
    sustenta en interfaces internas; el componente de visión puede separarse como servicio
    si el ATAM lo exige.
  - *Acceso a modelos:* las suscripciones Claude Pro y Gemini Pro no incluyen API; se usan
    como herramientas de desarrollo. El PMV usa la API de Gemini (nivel gratuito en
    desarrollo; nivel de pago para la selección de modelos, la evaluación final y la prueba
    de carga, por límites de tasa y uso de datos). D1.5 se calcula con tokens × precio de
    lista vigente registrado en configuración, no con el costo de las suscripciones.

- **2026-10-03 — Sprint 0: modelo provisional, acceso a la API y registro de métricas.**
  - *Modelo provisional:* `gemini-3.5-flash-lite` (versión reportada por la API:
    `3.5-flash-lite-07-2026`), temperatura 0. En una prueba con "hola", `gemini-3.5-flash`
    usó 177 tokens de razonamiento ("thinking") para 14 de respuesta, que se cobran como
    salida y añaden latencia; Flash-Lite no razonó por defecto (D1.3, D1.5). Es provisional:
    la selección se hace en el sprint 3 con el subconjunto de desarrollo.
  - *Identificador fijo:* no se usan alias `-latest`, que cambian de modelo sin aviso y
    romperían la reproducibilidad entre corridas.
  - *Precios:* se tomaron de fuentes secundarias porque la página oficial de precios no fue
    accesible desde el entorno de desarrollo; `config/precios.yaml` los marca como
    `verificado_oficial: false` y deben confirmarse antes de la evaluación. El tipo de cambio
    también queda en configuración, con fecha y fuente.
  - *Tokens de razonamiento:* se registran aparte y se suman a los de salida para el costo.
  - *Adaptador de Gemini sobre REST (`httpx`) en lugar del SDK:* control directo de la
    petición y de los metadatos de uso, una dependencia menos, y pruebas sin red.
  - *Huella de configuración:* SHA-256 de los YAML y del prompt, guardada en cada respuesta,
    para comprobar que las 5 corridas de evaluación usan la misma configuración.
  - *Evidencia:* respuesta a "hola" en 0.80–0.95 s, 95 + 16 tokens, S/ 0.00023 (precios sin
    verificar); 24 pruebas automatizadas en SQLite y Postgres.

- **2026-10-03 — Sprint 1: catálogo y recuperación (RAG de texto).**
  - *Multinegocio:* todo dato del catálogo, conversación y registro lleva `negocio_id`; la
    recuperación filtra por negocio para que nunca se mezclen catálogos.
  - *Qué se indexa:* un texto descriptivo por producto (nombre, categoría, descripción,
    atributos, colores y tallas) con multilingual-E5 (prefijos `query:`/`passage:`). Precio y
    stock **no** se indexan: tras recuperar, el motor lee los datos vigentes de la base y los
    entrega al modelo en una ficha por producto. Así un cambio de stock se refleja de inmediato
    sin reindexar y el modelo no responde con existencias desactualizadas.
  - *Políticas (envío, horarios, pagos, cambios):* se entregan completas en cada consulta
    (`politicas: siempre`), porque son pocas y cortas, y una consulta como "¿hacen delivery a
    Surco?" no debe depender de que la búsqueda relacione "delivery" con "Envíos". Queda la
    alternativa `politicas: recuperar` en configuración para compararlas con el subconjunto de
    desarrollo.
  - *Búsqueda exacta por similitud coseno en pgvector, sin índice aproximado (HNSW):* los
    catálogos de un microemprendimiento tienen decenas o cientos de productos; la búsqueda
    exacta es rápida a esa escala y es determinista, lo que favorece la reproducibilidad.
  - *Un índice por modelo de embeddings:* cada vector guarda su modelo, así se pueden comparar
    `multilingual-e5-base` (elegido por defecto) y `multilingual-e5-small` sobre el mismo
    catálogo sin borrar índices.
  - *Consulta de recuperación:* el mensaje actual y el anterior del cliente
    (`mensajes_cliente_en_consulta: 2`), para resolver preguntas de seguimiento ("¿y en negro?").
  - *Registro:* cada respuesta guarda los fragmentos recuperados con su puntaje y el modelo de
    embeddings; permitirá comparar con `productos_esperados` del corpus.
  - *Panel sin inicio de sesión* en este sprint (entorno controlado y local); el inicio de
    sesión se agrega en el sprint 3, antes de la prueba de usabilidad con M1.
  - *Catálogo de demostración ficticio* (tienda de ropa genérica, 20 productos) en
    `datos_demo/`; ningún dato real en el repositorio.
  - *Prompt v2:* plantilla con el nombre y el tono del negocio, las fichas de productos y las
    políticas; prohíbe inventar datos y tomar pedidos o pagos (fuera del alcance de preventa).
  - *Evidencia:* con Gemini 3.5 Flash-Lite y el catálogo de demostración, respuestas en
    0.65–1.11 s, ~1 050 tokens de entrada y ~S/ 0.0016 por respuesta (precios sin verificar);
    responde con stock real, variantes agotadas y precio propio de la variante, y no inventa
    marcas ausentes. En este entorno de desarrollo se probó con un codificador léxico de prueba
    porque Hugging Face no era accesible; la prueba con E5 real queda pendiente
    (`VENDE_PROBAR_E5=1`). 62 pruebas automatizadas en SQLite y en Postgres con pgvector.
