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
