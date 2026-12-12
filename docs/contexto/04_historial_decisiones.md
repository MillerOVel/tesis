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

- **2026-10-03 — Precios y tipo de cambio verificados.** Gemini 3.5 Flash-Lite, nivel de pago:
  US$ 0.30 por millón de tokens de entrada (texto, imagen, video o audio) y US$ 2.50 de salida,
  incluidos los de razonamiento (página oficial de precios de la API de Gemini). Tipo de cambio
  SBS venta S/ 3.442 por dólar (3 de octubre de 2026). La misma página confirma que en el
  nivel gratuito Google usa los datos para mejorar sus productos y en el de pago no: la
  evaluación final debe correr en el nivel de pago.

- **2026-10-03 — Prueba en el equipo del autor (Docker, E5 real).** Imagen construida con
  PyTorch CPU; E5 indexó el catálogo. Tiempos: primera respuesta 11.6 s, de los cuales 9.8 s
  fueron la carga de E5; las siguientes, 1.8–2.4 s (recuperación ~45 ms; generación
  1.8–2.3 s). *Decisión:* cargar los modelos de embeddings al arrancar la aplicación, antes de
  atender al primer cliente, para que ninguna respuesta incluya la carga del modelo (D1.3).

- **2026-10-03 — Sprint 2: componente de visión.**
  - *Dos rutas para la foto del cliente y su fusión (OE3):* (1) CLIP compara la foto con las
    fotos del catálogo (imagen contra imagen); (2) el modelo multimodal (el mismo de la
    generación) describe la foto en JSON con esquema (categoría, colores, atributos, si es
    moda) y esa descripción se busca con E5 junto con el texto del cliente. Las listas se
    combinan con *Reciprocal Rank Fusion*, puntaje = Σ 1/(k + posición), k = 60 (Cormack,
    Clarke y Büttcher, 2009, https://doi.org/10.1145/1571941.1572114), que no exige que los
    puntajes de CLIP y E5 estén en la misma escala. `estrategia: clip | descripcion | fusion`
    queda en configuración para compararlas con el subconjunto de desarrollo; por defecto,
    `fusion`.
  - *La descripción también se entrega al modelo que responde*, para que pueda decir si los
    productos recuperados se parecen o no a la foto. La imagen no se envía dos veces al
    modelo (solo en el análisis), para no duplicar el costo de tokens de imagen.
  - *Resolución de imagen configurable:* medido con Gemini 3.5 Flash-Lite, una imagen cuesta
    256 tokens en resolución baja, 529 en media y 1 089 en alta. Por defecto, media; la
    comparación con el subconjunto de desarrollo decidirá (costo D1.5 frente a D3.2).
  - *Interruptor (D3.3):* con `habilitada: false` la foto no se analiza; el modelo solo sabe
    que el cliente envió una foto que no puede ver. Así se miden las mismas consultas con y
    sin visión.
  - *Degradación ante fallas:* si el análisis de la imagen falla, se sigue con la otra ruta y
    el error queda en el registro (`vision_detalle.errores`).
  - *Registro:* por respuesta, si hubo foto, la estrategia aplicada, el tiempo de la etapa
    "imagen", los tokens de visión por separado (incluidos en el total y en el costo), la
    descripción y los productos de cada ruta.
  - *Fotos de clientes:* se guardan solo en el volumen local, nunca en el repositorio
    (Ley N.º 29733); `guardar_imagenes_clientes: false` evita guardarlas.
  - *Panel: producto desde una foto:* el modelo propone nombre, categoría, colores, talla (solo
    si se lee en una etiqueta) y atributos; el dueño corrige y completa precio y stock. El costo
    de este análisis no entra en el costo por conversación (D1.5), que mide la atención al
    cliente.
  - *Fotos del catálogo de demostración:* de Pexels o Unsplash (licencias que permiten uso y
    modificación), con fuente y autor en `datos_demo/fotos/fuentes.csv`.
  - *Prompt v3:* sección de la foto del cliente; prohíbe mostrar los códigos internos de
    producto (en una prueba el agente mostró "[P34]") y tomar reservas.
  - *Evidencia:* con Gemini real y fotos dibujadas: polerón gris → recomienda el polerón con
    capucha gris jaspeado (3.4 s, de ellos 2.1 s de análisis de imagen); polo rojo → dice que
    no hay rojos y ofrece los colores disponibles; taza → aclara que la tienda vende ropa; con
    visión desactivada pide al cliente que describa la prenda. En el panel, la foto del polerón
    produjo "Polerón con capucha y bolsillo canguro", categoría polerones, colores gris y gris
    oscuro. CLIP real no pudo probarse en el entorno de desarrollo (Hugging Face bloqueado); se
    probó con un codificador falso. 89 pruebas automatizadas en SQLite y en Postgres.

- **2026-10-04 — Fotos del catálogo de demostración y consultas con imagen de prueba.**
  - 38 fotos de catálogo (1–2 por producto, `datos_demo/fotos/<clave>_<n>.jpg`) y 9 fotos de
    consulta con su producto esperado (`datos_demo/consultas_imagen/consultas.csv`),
    descargadas por el autor de bancos de imágenes libres. **Pendiente:** registrar fuente,
    autor y licencia de cada foto en `datos_demo/fotos/fuentes.csv` antes de usarlas en la
    tesis. Algunas fotos muestran logotipos de marcas o modelos; son solo de demostración.
  - Se ajustaron colores de variantes del catálogo ficticio para que coincidan con las fotos
    (gorra azul, falda marrón y guinda, top azul marino, sandalias dorado y plateado, etc.).
  - *Resultado con Gemini real y estrategia `descripcion`* (`scripts/probar_fotos.py`): 9 de 9
    consultas con el producto esperado en primer lugar y respuesta correcta; en "zapatillas
    azules" el agente aclaró que solo hay zapatillas blancas. Tiempo 2.3–3.7 s por consulta
    (análisis de imagen 1.3–2.9 s); costo S/ 0.0034–0.0046 por respuesta. CLIP y `fusion`
    quedan por probar en el equipo del autor.
  - *Hallazgo:* en el nivel gratuito, 9 consultas con foto seguidas (2 llamadas cada una)
    agotaron la cuota por minuto (error 429); la evaluación y la prueba de carga requieren el
    nivel de pago. El script tiene `--pausa` para desarrollo en el nivel gratuito.

- **2026-10-04 — Prueba de visión en el equipo del autor (E5 y CLIP reales, nivel gratuito).**
  - *`fusion`:* 9 de 9 consultas con el producto esperado en primer lugar y respuesta correcta
    (en "zapatillas azules" aclaró que no hay azules). Tiempo total 3.3–17.1 s: el análisis de
    imagen varió entre 2.2 y 12.8 s, y una respuesta con visión desactivada llegó a 22 s solo
    en generación. *Interpretación:* la variabilidad viene de la latencia de la API en el nivel
    gratuito; la primera consulta incluyó además la carga de CLIP (el script no precargaba).
    D1.3 debe medirse en el nivel de pago; si los picos persisten, evaluar la resolución
    `baja` y otro modelo en el sprint 3.
  - *`clip`:* solo 1 de 9 en primer lugar y respuestas evasivas ("no puedo ver la foto").
    *Causas:* (1) la ruta de texto con la frase genérica "¿Tienen algo así?" entraba a la
    fusión y empujaba siempre los mismos productos (cárdigan, casaca, leggings); (2) la
    instrucción para el caso sin descripción hacía dudar al modelo. *Decisión:* en la
    estrategia `clip` la foto se busca solo por imagen (el texto llega al modelo que responde,
    no a la búsqueda; si CLIP falla, se usa el texto) y la instrucción indica que el primer
    producto es el más parecido visualmente. Así cada estrategia mide una sola ruta (`clip`,
    `descripcion`) o su combinación (`fusion`), lo que permite atribuir la ganancia en la
    comparación del sprint 3. Además, el script precarga los modelos antes de medir.

- **2026-10-04 — Comparación preliminar de estrategias de visión (9 consultas de prueba).**
  No es la evaluación de la tesis (el corpus M2 y su partición 20/80 aún no existen) ni usa
  las 5 corridas del protocolo; sirve para orientar el diseño.

  | Estrategia | Producto esperado 1.º | Respuesta correcta | Tiempo total | Análisis de imagen | Costo por respuesta |
  |---|---|---|---|---|---|
  | `descripcion` | 9/9 | 9/9 | 2.3–3.7 s | 1.3–2.9 s | S/ 0.0034–0.0046 |
  | `clip` (corregida) | 8/9 | 7/9 | 1.0–2.6 s | 0.05–0.43 s | S/ 0.0017–0.0025 |
  | `fusion` | 9/9 | 9/9 | 3.3–17.1 s* | 2.2–12.8 s* | S/ 0.0037–0.0046 |

  *Picos de latencia de la API en el nivel gratuito. Fallas de `clip`: el polo blanco quedó
  segundo detrás de la blusa blanca, y ante las zapatillas azules ofreció las blancas sin
  advertir la diferencia de color (sin descripción, el modelo no conoce el color de la foto).
  *Lectura:* `clip` cuesta la mitad y responde más rápido porque no llama al modelo para
  analizar la imagen, pero pierde atributos como el color; la descripción los aporta. La
  elección final se hará en el sprint 3 con el subconjunto de desarrollo, ponderando D3.2,
  D1.3 y D1.5.

- **2026-10-04 — Inicio de sesión del panel (sprint 3).**
  - *Registro abierto:* el microemprendedor crea su negocio y su cuenta desde el panel
    (`/panel/registro`), sin intervención del desarrollador; así la creación de la cuenta puede
    ser una tarea más de la prueba de usabilidad (D2.2) y no exige código (D2.1). Un usuario
    por negocio.
  - *Contraseñas:* hash scrypt de la biblioteca estándar de Python (función de derivación
    resistente a ataques por fuerza bruta con hardware especializado), con sal aleatoria; no
    se agregó ninguna dependencia.
  - *Sesiones en la base, no en una cookie firmada:* la cookie lleva un token aleatorio y la
    base guarda solo su SHA-256; cerrar sesión la invalida en el servidor. Cookie `HttpOnly`,
    `SameSite=Lax` y `Secure` configurable (`VENDE_COOKIE_SEGURA=1` con HTTPS).
  - *Protección de formularios:* token CSRF por sesión en cada formulario del panel. Otro
    negocio responde 404 para no revelar qué negocios existen. El chat web sigue público
    porque es el canal del cliente.
  - *Fotos:* `/medios` sigue siendo público; las fotos de clientes y las pendientes usan nombres
    aleatorios de 128 bits, imposibles de adivinar. Si el PMV saliera del entorno controlado,
    habría que servirlas con control de acceso.
  - *Usuario de demostración:* `cargar_demo` crea el usuario `moda-demo` con la clave de
    `VENDE_DEMO_CLAVE` (en `.env`, fuera del repositorio).

- **2026-10-04 — Bot de Telegram y API de mensajes (sprint 3).**
  - *API JSON `POST /api/{slug}/mensajes`:* el bot no llama al motor directamente, sino por
    HTTP. Así el contenedor del bot no carga E5 ni CLIP (≈ 2 GB de memoria más), el canal se
    puede cambiar sin tocar el motor (D1.2) y la misma API sirve a la prueba de carga (D1.4,
    canal `carga`, separable en el registro).
  - *`httpx` en lugar de `python-telegram-bot`* (cambio respecto del plan): el bot solo usa
    cuatro métodos de la API de Telegram (`getUpdates` con sondeo largo, `sendMessage`,
    `sendChatAction`, `getFile`); `httpx` ya era dependencia y permite probar el bot de punta a
    punta contra la aplicación real con el proveedor falso.
  - *Una conversación por chat, persistente:* `conversacion.ref_externa` guarda un HMAC-SHA256
    del id del chat con el token del bot como clave (seudonimización, Ley N.º 29733); el id
    real no sale del bot. `/start` empieza una conversación nueva. Si se cambia el token, las
    conversaciones empiezan de cero.
  - *Concurrencia:* chats distintos se atienden en paralelo (8 hilos); los mensajes de un mismo
    chat, en orden. Solo chats privados, texto y fotos (incluida la foto enviada como archivo,
    hasta 5 MB como en el chat web).
  - *Token:* los registros de `httpx` se silencian en el bot porque incluyen la URL con el token,
    y los errores propios no la incluyen (hay una prueba para eso).

- **2026-10-04 — Corpus: formato, partición y corpus sintético (sprint 3).**
  - *Corpus sintético mientras se reúne M2:* Miller decidió avanzar con datos sintéticos. Las 60
    consultas de `datos_demo/corpus_sintetico/` (12 por tipo) se escribieron sobre el catálogo
    ficticio y solo sirven para construir y probar el cargador, la partición y el arnés. No se
    usan para indicadores: la tesis exige consultas reales de M1, anonimizadas y con respuesta
    de referencia confirmada por el dueño. Los conjuntos de datos publicados que cita la tesis
    (U-NEED, VOGUE, MMD, Fashion IQ) no sirven como M2: otro idioma, otros catálogos y, en la
    mayoría, datos de laboratorio, que la propia tesis señala como limitación.
  - *Productos esperados por nombre:* se identifican por el nombre del producto en el catálogo
    (comparación sin tildes ni mayúsculas) en lugar de un código, que el panel no pide. Si el
    dueño renombra un producto, `scripts.corpus validar --catalogo` lo detecta.
  - *Partición:* estratificada por tipo de consulta (Raschka, 2018), con el tipo "imagen" como
    estrato, lo que conserva la proporción de consultas con imagen. En cada tipo se ordenan los
    ids, se barajan con la semilla de `config/evaluacion.yaml` y van a desarrollo
    round(n × 0.2) consultas, con la mitad redondeada hacia arriba. No se rehace: el script se
    niega si el corpus ya tiene partición o si existe el archivo de salida, y guarda un
    manifiesto con la semilla y las huellas SHA-256 de entrada y salida.
  - *`config/evaluacion.yaml` aparte:* la partición y las repeticiones no cambian las
    respuestas del agente, así que no entran en la huella de la configuración.

- **2026-10-04 — Panel para la prueba de usabilidad (sprint 3, D2).**
  - *Secciones:* el panel pasó de una sola página larga (20 productos empujaban el tono y las
    políticas fuera de la vista en el celular) a cuatro secciones con navegación fija:
    Productos, Stock, Mi negocio y Probar. Cada tarea de configuración de la prueba de
    usabilidad (D2.2–D2.4) empieza en una sección con nombre propio.
  - *Revisión de D2.1 (parámetros configurables sin código):* catálogo (productos, variantes,
    fotos, características, alta desde foto con IA), precios (del producto y por variante),
    envío, horario, pagos, cambios, tono y nombre del negocio se editan en el panel. A = 0
    parámetros que requieran código; el nombre del negocio no se podía cambiar tras el registro
    y se agregó.
  - *Stock rápido:* una página con todas las variantes y un solo botón para guardar; no
    reindexa porque el stock se lee vigente al responder.
  - *Ayudas:* lista "Prepara tu asistente" con lo que falta (productos, fotos, envío, horario,
    tono) y enlaces directos; ejemplos en cada política; búsqueda de productos sin tildes.
  - *Celular:* productos como tarjetas con miniatura, precio y stock (aviso de agotado o de
    pocas unidades) y variantes del formulario como tarjetas con etiqueta en cada campo;
    revisado en un viewport de 375 × 812.

- **2026-10-04 — Adaptador GPT-4o y arnés de evaluación (sprint 3).**
  - *Adaptador OpenAI (`app/motor/gpt.py`):* misma interfaz que Gemini (Chat Completions por
    REST con `httpx`), así el motor y la visión no cambian al cambiar de proveedor (D1.2).
    Modelos verificados en la documentación oficial el 4 de octubre de 2026: instantáneas fijas
    `gpt-4o-2024-11-20` (US$ 2.50 / 10.00 por millón de tokens de entrada / salida) y
    `gpt-4o-mini-2024-07-18` (US$ 0.15 / 0.60); `gpt-4o-2024-05-13` se retira el 23 de octubre
    de 2026 y no se usa. GPT-4o no tiene resolución "media" de imagen: baja → `low`,
    media → `auto`, alta → `high`. El análisis de imagen usa salidas estructuradas en modo
    estricto; el esquema se adapta (todas las propiedades requeridas, las opcionales admiten
    null). Sin `OPENAI_API_KEY`, la comparación con GPT-4o queda pendiente (decisión de Miller).
  - *Arnés (`app/evaluacion/arnes.py`, `scripts/evaluar.py`):* cada consulta se ejecuta N veces
    (5 por `config/evaluacion.yaml`), siempre en una conversación nueva, con canal `evaluacion`.
    Resume por tipo y en total el tiempo y el costo por respuesta (media, desviación estándar,
    mínimo y máximo) y exporta una planilla de calificación por evaluador (1 = correcta,
    0 = incorrecta) para el kappa de Cohen. D3.1–D3.3 salen de esa calificación, no del arnés.
  - *Acierto de la recuperación:* porcentaje de consultas con algún producto esperado entre los
    recuperados, por repetición. Es una métrica auxiliar para la selección (no es un indicador
    de la tesis) y no se calcula en consultas sin productos esperados.
  - *Variantes:* `config/variantes_seleccion.yaml` declara las configuraciones candidatas como
    cambios sobre `config/`; el arnés valida cada cambio y recalcula la huella, para que cada
    respuesta registrada identifique su configuración exacta. Los prompts se varían editando
    sus archivos.
  - *Evaluación final una sola vez:* el subconjunto de evaluación solo corre con
    `--evaluacion-final`, sin variantes, y deja una marca por corpus (con y sin visión); una
    segunda corrida se rechaza.
  - *Prueba de punta a punta (nivel gratuito, corpus sintético, 10 consultas de desarrollo,
    1 repetición; no es la selección):* `fusion` 2.37 s y S/ 0.00225 por respuesta, `clip`
    1.77 s y S/ 0.00184; ambas recuperaron un producto esperado en 10 de 10. Hallazgo para la
    calificación: ante "sandalias doradas en 36", el agente dijo que la 36 "se acaba de agotar"
    en lugar de ofrecer la 36 plateada.

- **2026-10-04 — Rediseño del front (antes del sprint 4).** Miller pidió un front moderno,
  "empresarial", responsivo y dinámico, y delegó las decisiones de diseño.
  - *Sin paso de compilación:* se mantiene Jinja + HTMX; un sistema de diseño propio en
    `app/static/css/vende.css` (tokens de color, tipografía Inter, componentes) y JavaScript
    sin dependencias (`panel.js`, `chat.js`). Los archivos estáticos llevan la huella de su
    contenido en la URL para que el navegador no use versiones viejas.
  - *Identidad:* índigo como color de marca (validado para gráficos: contraste ≥ 3:1 sobre la
    superficie clara y la oscura), grises neutros, íconos de trazo propios y modo oscuro
    (preferencia del sistema o botón).
  - *Panel:* barra lateral en escritorio y barra inferior en el celular; nueva página de
    Inicio con indicadores (productos, variantes agotadas, conversaciones de 7 días frente a
    los 7 previos, tiempo medio de respuesta), conversaciones por día (14 días, con tabla
    accesible) y últimas consultas; solo cuenta canales de clientes (web, Telegram, API), no
    evaluación ni pruebas. Catálogo con tarjetas, filtros por categoría, agotados y sin foto.
    Stock, nombre, tono y políticas se guardan sin recargar (HTMX) con avisos; sin JavaScript
    siguen funcionando con redirección. Confirmación antes de eliminar.
  - *Chat del cliente:* estilo mensajería, con sugerencias iniciales, vista previa de la foto,
    "escribiendo…" y formato seguro de la respuesta (negrita y viñetas; el resto se escapa).
    Las métricas (tiempo, tokens, costo) solo se muestran en la vista previa del panel
    (`?metricas=1`); el cliente ya no las ve.
  - *Revisión:* escritorio (1366 × 860) y celular (375 × 812), claro y oscuro; ninguna página
    se desborda a lo ancho en el celular.
  - *Microinteracciones (pedido de Miller):* las tarjetas de producto se elevan con sombra
    profunda y la foto se acerca dentro del borde redondeado; los botones primarios brillan
    al pasar el cursor y todos los botones (incluidos + y − del stock) se reducen al
    presionarlos; los campos pasan a borde violeta con resplandor al escribir; en el chat los
    mensajes se deslizan desde abajo y "escribiendo…" se muestra al menos 0.9 s; en Stock,
    "Agotado" lleva un punto que palpita y aparece al momento al bajar una variante a 0. Con
    "reducir movimiento" activado en el sistema, las animaciones no se repiten.
  - *Toques acogedores (pedido de Miller):* una alpaca con chalina andina en el color de la
    marca acompaña el saludo de Inicio; está quieta y solo reacciona cuando el cursor se
    acerca (saltito, reverencia, orejas y una frase amable). Fondo con grano de papel muy
    tenue y una luz cálida que respira cada 16 s. Las tarjetas se iluminan con un resplandor
    bronce suave al pasar el cursor. Marcas de agua de colinas, hojas y flores silvestres detrás
    del gráfico, en los estados vacíos y en el espacio libre del menú. Los íconos del menú
    rebotan "blanditos". Todo es decorativo (aria-hidden) y respeta "reducir movimiento".

- **2026-10-04 — Indicadores D1.4, D1.5 y D3 (sprint 4).** Fórmulas de `02_requisitos_pmv.md`;
  las definiciones operativas siguientes son decisiones de implementación que conviene validar
  con el asesor.
  - *D3 desde las planillas (`scripts.indicadores`):* el acuerdo se mide con κ de Cohen sobre
    todas las respuestas calificadas (consulta × repetición). Si hay desacuerdos, el script no
    calcula nada: genera `desacuerdos.csv` para resolverlos por consenso entre los evaluadores
    (`consenso.csv`), y la calificación final es la coincidente o la de consenso. D3.1 y D3.2 se
    calculan por repetición y se informan con media y desviación estándar entre repeticiones;
    D3.3 es la diferencia de D3.2 con y sin visión por repetición (exige las mismas consultas
    con imagen en ambas corridas).
  - *D1.4 (`scripts.carga`):* escenarios solo texto, con imagen y mixto
    (`config/evaluacion.yaml`), con niveles crecientes de conversaciones simultáneas (1, 2, 4,
    8, 16, 32) de 3 mensajes cada una, por la API (canal `carga`). Un nivel se *atiende* si
    todas sus conversaciones reciben todas sus respuestas sin error y cada una en ≤ 10 s
    medidos desde el cliente (criterio de D1.3; Nielsen, 1993). Aᵢ es el mayor nivel atendido
    antes del primero que no lo es; D1.4 = ΣAᵢ/n. Es una definición conservadora: también se
    guarda cuántas conversaciones se atendieron en cada nivel, por si se prefiere otra.
  - *Demanda pico:* L = λ·W con λ en conversaciones por hora y W en minutos (÷ 60).
  - *D1.5:* C = costo de modelos de todas las respuestas de la prueba de carga (también las
    fallidas) + costo del servidor prorrateado por la duración de la prueba (costo mensual ÷
    730 h × horas); N = conversaciones atendidas. Sin costo de servidor definido, el script lo
    indica y reporta solo el costo de modelos.
  - *Costo de atención manual:* RMV S/ 1 230 ÷ (48 h × 52/12 semanas = 208 h) = S/ 5.91 por
    hora, × minutos de atención por conversación (M1) ÷ 60. Otra convención usual en el Perú
    es 240 h (30 días × 8 h); con 208 h el costo manual es mayor, así que conviene
    confirmarla con el asesor.
  - *Prueba de humo (nivel gratuito, corpus sintético, niveles 1 y 2; no es la medición):* el
    flujo completo funciona; el nivel gratuito corta la prueba por el límite de solicitudes por
    minuto y una conversación con foto superó los 10 s. D1.4 y D1.5 deben medirse en el nivel
    de pago.
- **2026-10-20 — Entorno sin Docker local y despliegue.** El equipo del autor no puede correr
  Docker, así que se agrega `.devcontainer/` para usar GitHub Codespaces (Python 3.12, uv y
  Docker dentro de una máquina de 2 núcleos y 8 GB; el `.env` se arma con los secretos de
  Codespaces). Sirve para desarrollar y hacer demostraciones, no como servidor permanente.
  Se descarta Vercel: sus funciones arrancan en frío y tendrían que cargar E5 y CLIP en cada
  arranque (afecta D1.3), no tienen disco permanente para las fotos y no admiten el proceso
  continuo del bot de Telegram; además contradiría el despliegue en un servidor con Docker
  Compose que describe el Capítulo III. El despliegue para M1, D1.4 y D1.5 será un VPS con
  Docker (pendiente elegir proveedor y registrar su costo mensual en `config/evaluacion.yaml`).
- **2026-10-25 — Servidor del PMV.** Contabo Cloud VPS 6 (6 vCPU, 12 GB de RAM, 200 GB SSD,
  Ubuntu 24.04, región Unión Europea), US$ 9.00 al mes sin permanencia ni costo de
  instalación. Se eligió por precio entre los VPS con 8 GB o más (la app usa unos 2.4 GB y la
  prueba de carga necesita margen); la región UE no tiene recargo y la latencia extra desde
  Lima es pequeña frente a la generación. Costo registrado para D1.5:
  `infraestructura_pen_mes: 30.98` (US$ 9.00 × 3.442). Despliegue con
  `docker-compose.prod.yml`: Caddy con HTTPS automático, base de datos y aplicación sin
  puertos públicos, contraseña de Postgres propia y respaldo diario (`docs/despliegue.md`).
- **2026-10-25 — Segundo avance (EP2).**
  - *Título y objetivo:* Miller confirmó la observación del primer avance; título, problema
    general, objetivo general, delimitación y matriz pasan a "diseñar y validar".
  - *GPT-4o → GPT-6 Luna:* OpenAI retira las instantáneas de GPT-4o el 14 de enero de 2027 y
    recomienda `gpt-6-luna` (texto e imágenes, US$ 0.10 / 0.50 por millón de tokens). Es un
    modelo de razonamiento: la API acepta `temperature` solo con `reasoning_effort: "none"`, así
    que la configuración admite `esfuerzo_razonamiento` y la variante `luna-fusion` lo fija en
    "none". No publica instantáneas con fecha: se registra la versión que reporta la API.
  - *D1.2:* la primera medición dio 5/6 (83.3 %): el motor importaba la búsqueda por imagen de
    pgvector (`productos_por_imagen`) en lugar de usarla por la interfaz. Se agregó
    `recuperar_por_imagen` a `Recuperador` y una prueba con un recuperador espía; segunda
    medición 6/6 (100 %). D1.1 = 8/8 RF y D2.1 = 4/4 parámetros (100 %).
  - *Medición preliminar en el VPS* (corpus sintético, desarrollo, 3 repeticiones, nivel
    gratuito): 30/30 sin errores; 1.59 s de media (texto 1.13 s, imagen 3.43 s); S/ 0.0022 por
    respuesta. No es D1.3 ni D1.5.
  - *Entrevistas a M1 y corpus M2:* reprogramados para el siguiente entregable.
- **2026-10-25 — Comparación preliminar Gemini frente a GPT-6 Luna (antecedente de la
  selección, no es la selección).** Corpus sintético, subconjunto de desarrollo (10 consultas,
  2 con imagen), 3 repeticiones, fusión, en el VPS y con ambas API en nivel de pago (clave de
  Gemini rotada antes de activar la facturación). Gemini 3.5 Flash-Lite: 30/30 sin error,
  1.45 s de media (texto 1.15 s, imagen 2.66 s; máximo 4.69 s), 1 291 / 100 tokens,
  S/ 0.0022 por respuesta. GPT-6 Luna (razonamiento "none"): 30/30, 2.15 s (texto 1.77 s,
  imagen 3.63 s; máximo 4.52 s), 1 248 / 62 tokens, S/ 0.00054. Gemini es ~0.7 s más rápido;
  Luna cuesta ~1/4. Ambos recuperaron el producto esperado en el 100 %; la corrección de las
  respuestas la decide la calificación con el corpus M2. Registrada en la tesis (Tabla de la
  sección 3.6.4) como verificación del cambio de proveedor (D1.2). Créditos disponibles:
  ~S/ 20 en Gemini; la prueba costó ~S/ 0.08.
- **2026-11-08 — Observaciones del profesor al segundo avance (nota 15).** Miller aprobó los
  puntos 1 a 12 y dejó para después la aclaración de la delimitación (punto 13).
  - *Artefacto:* pasa a ser la **plataforma**, especificada en su arquitectura e implementada en
    el PMV (Tabla 1, matriz, delimitación, metodología, problema y objetivo generales, PE4 y OE4).
    La arquitectura es la forma en que se especifica la plataforma, no el artefacto en sí.
  - *PE1* se reescribe como "¿Cómo diseñar la arquitectura de la plataforma e implementarla en un
    PMV…?", alineado con OE1.
  - *Revisión de la literatura:* se informa con el diagrama de flujo de PRISMA 2020 (Page et al.,
    2021), que reemplaza la tabla de etapas; se mantiene como limitación que no es una revisión
    sistemática completa (sin evaluación de calidad ni lectura de todos los elegibles).
  - *Instrumentos en anexos:* A guía de entrevista, B ficha de consultas, C casos de prueba y ficha
    de evaluación, D ficha de expertos (V de Aiken), E plantilla de escenarios y árbol de utilidad,
    F SUS en español (Sevilla-Gonzalez et al., 2020; α = 0.812 con 88 usuarios). Por el tamaño de
    M1, la confiabilidad del SUS se sustenta en el valor publicado; el α de M1 se reporta solo como
    referencia.
  - *Otros anexos* (al 8 de noviembre; el 20 de noviembre el diccionario pasó a la sección 3.2.4,
    Tabla 15, y el código y los sprints quedaron como Anexos H e I): G registro de la búsqueda,
    H diccionario de datos (11 tablas), I código de las
    interfaces y de `fusionar_rrf` (solo eso, para no alargar), J documentación de los sprints.
  - *Capítulo III:* la sección 3.1 toma el nombre de la fase 1 y la introducción indica qué fase
    cubre cada sección (3.5 y 3.6 = fase 5); nueva tabla de capas; todas las ecuaciones se citan en
    el texto; la tabla de pruebas agrega ejecutadas, aprobadas y fallidas (191/191, 0 fallidas, 2
    a pedido; corrida del 8 de noviembre sobre el código de `0374f1e`).
  - *Fechas reales de los sprints:* según el repositorio, los sprints 0 a 4 se integraron el 3 de
    octubre de 2026 (PR 1 a 7), antes del calendario de sprints de dos semanas. El Anexo J lo dice
    así y la metodología pasa a "sprints de hasta dos semanas".
- **2026-11-20 — Tercer avance (EP3) con datos ilustrativos.** El profesor pidió el EP3 para el
  viernes 20 de noviembre y las entrevistas a M1 se hacen del 19 al 21. Para que revise la forma
  de presentar los resultados, la sección 3.1.1 y el Capítulo IV se redactaron completos con
  valores ilustrativos generados con las funciones de indicadores del PMV
  (`app/evaluacion/indicadores.py`, `costos.py`; semilla 20261119). Decisión: los datos se
  rotulan **una vez** como ilustrativos (nota al inicio del Cap. IV y fuente de cada tabla), no se
  presentan como reales. Al llegar los datos de campo se reemplazan los valores sin cambiar la
  estructura y se retira la nota. La contrastación, al no haber hipótesis, compara los dieciséis
  indicadores con sus criterios (Tabla de cumplimiento), responde PE1–PE4 y contrasta con los
  antecedentes (Jadav, 2025; Vy et al., 2025; Balachandran y Masum, 2025a). Conclusiones y
  recomendaciones siguen comentadas hasta la semana 14.
- **2026-11-20 — Carátula según la guía del aula virtual.** La guía de formato es solo la carátula
  "Trabajo de Investigación y Evidencias APA". La carátula pasa a "TRABAJO DE INVESTIGACIÓN … PARA
  OBTENER EL GRADO DE BACHILLER EN CIENCIAS CON MENCIÓN EN INGENIERÍA DE SISTEMAS", con autor y
  asesor (Dr. Paul Miller Tocto Inga) con sus ORCID, y la página ii "Citar/How to cite" en IEEE y
  APA 7. Se corrigieron dos inconsistencias de la plantilla: el año (2026 en ambas referencias) y
  la cita APA con los dos apellidos, como en la referencia. Las páginas preliminares se numeran en
  romanos en minúscula (opción `es-lcroman` de babel), como en la guía. En el cuerpo se mantiene
  "tesis".
- **2026-11-20 — Verificación de los 67 DOI.** 54 en Crossref con título coincidente y 12 en
  doi.org (arXiv, DataCite); el de Malvin et al. (2022) no existía y se corrigió a
  `10.46338/ijetae0222_15`.
- **2026-11-20 — Observaciones a los compañeros aplicadas a esta tesis.** (a) Tabla 1: nueva
  columna "Fuente de datos" (instrumento o registro de donde sale cada indicador) y "Fuente de la
  medida" pasa a "Fuente bibliográfica". (b) Introducción: párrafo con el contenido de cada
  capítulo. (c) Modelo entidad-relación (Figura 11) en página horizontal y ampliado 1.5 veces para
  que se lea. (d) Capítulo III: tabla de producto y evidencia de cierre de cada fase del método.
  (e) Verbos en pasado en los Capítulos I y II para las actividades realizadas; los criterios de
  validación, en presente. M1 participó en octubre y noviembre, y M2 se reunió en noviembre.
  (f) Cifras sin cita: se citaron los puntajes SUS de las plataformas revisadas. La recomendación
  de PRISMA ya estaba en el borrador de recomendaciones.
- **2026-11-20 — Entrega del código y manuales (observación 24).** Se sigue la recomendación: el
  repositorio se hace público al entregar, con la etiqueta `v1.0`, y la tesis la cita (Anexo K).
  La dirección del PMV va en el manual de usuario (Anexo J), "disponible durante el periodo de
  evaluación"; la cuenta de demostración se entrega al jurado por separado; en la sustentación,
  demo en vivo y video de respaldo. Revisión del historial de git: sin claves ni archivos
  sensibles (patrones de claves de Gemini, OpenAI, Telegram, llaves privadas y `.env`).
  Pendiente antes de publicar la dirección: límite de solicitudes (hoy no hay en la aplicación
  ni en Caddy, y el registro del panel es abierto), tope de gasto en la API y actualizar el
  README (título "Diseño y validación…" y GPT-6 Luna en lugar de GPT-4o).
- **2026-11-20 — Datos de campo de M1 y M2 en la sección 3.1.1.** M1 queda en cinco negocios (el
  sexto no completó la entrevista; la tesis admite de cinco a ocho). Las capturas se transcribieron
  con Gemini con un prompt fijo de anonimización y codificación (`datos_locales/
  prompt_transcripcion_chats.txt`), y se depuraron los duplicados (N2 repetido y conversaciones
  duplicadas que señaló Gemini). Hallazgos que entran a la tesis: 46 % de las consultas es el
  mensaje automático de Marketplace, los cinco negocios usan precio por mayor (se registra como
  política del negocio) y las consultas con foto son 3.7 % frente al 20-30 % declarado. Decisión:
  el subconjunto con imagen se completa con historiales de WhatsApp de los mismos negocios hasta
  122 consultas; mientras tanto, el Capítulo IV sigue ilustrativo, recalculado con los tamaños
  reales (321 consultas de evaluación, 12 con imagen) y con los criterios de D1.4 (≥ 2.60) y D1.5
  (< S/ 0.690) calculados con M1.
- **2026-11-28 — Observaciones del EP3 (nota 15) y de los compañeros.** Rama `ep4`. Repositorio
  público (antes, revisión de historial sin claves ni datos personales). Cambios: tablas del Cap.
  IV y de los anexos citadas en el texto y "Ecuación" con mayúscula; documentación de sprints en
  la sección 3.5.4 (el Anexo I pasó al cuerpo; Manual de usuario = Anexo I, Manual técnico =
  Anexo J); sección 3.6 reestructurada según la Unidad II e ISO/IEC/IEEE 29119-3 (matriz de
  trazabilidad, 26 casos CP, 6 defectos DEF, cobertura 93.3 %, seguridad OWASP WSTG 4.2,
  anonimización frente a seudonimización); introducción con propósito, metodología y resultados;
  BPMN del proceso actual (OMG, 2011) y muestra real del corpus en la 3.1.1 (en `latex.py`);
  tabla de parámetros con fuente; IDE (VS Code) en la pila; anexos en formato APA (etiqueta y
  título en líneas separadas); ER con todas las columnas; Anexo H con el código de los
  componentes principales (letra de 7 pt); URL de la Constitución corregida. Evidencia EV-01 en
  `docs/evidencias/`. Pendiente: Anexo F (SUS), dedicatoria y agradecimiento, auditoría de
  dependencias (pip-audit), resultados de campo del Cap. IV y resultados en la introducción.
- **2026-11-30 — Derivación al dueño (sprint 5, RF09).** Origen: observación en la presentación
  del PMV en el curso ("que el agente avise al vendedor cuando hay una venta"). Se consideró
  dentro del alcance porque no cierra la venta: la deriva, que es donde termina la preventa (en
  el proceso actual el cliente pasa a WhatsApp). Decisiones: (1) el modelo marca la derivación en
  la misma respuesta (`<<DERIVAR compra|consulta | resumen>>`, prompt `sistema_v4.md`), sin una
  segunda llamada, para no sumar tiempo ni costo; (2) el texto para el cliente sale de plantillas
  en `config/agente.yaml`, no del modelo, para no arriesgar números inventados; el enlace wa.me
  lleva solo el código (con el resumen era demasiado largo); (3) un aviso pendiente por
  conversación, que solo vuelve a notificar si una consulta pasa a compra; (4) el envío al dueño
  va en segundo plano tras guardar la respuesta (fuera de D1.3) y no se envía en `evaluacion` ni
  `carga`; (5) interfaz `Notificador` (Telegram, nulo, falsa), séptimo componente de D1.2;
  (6) privacidad: al cliente se le da el WhatsApp del negocio en lugar de pedirle datos; solo se
  guarda el chat de Telegram del dueño, que lo vincula con un código de un solo uso (128 bits,
  30 min, se guarda su SHA-256). En la tesis: RF09 sin indicador propio (se verifica con CP-27 a
  CP-31), D1.1 = 9/9, D1.2 = 7/7, 215 pruebas, cobertura 15/16 = 93.8 %, sexta migración. La
  clave de Gemini del `.env` local era otra (401); se copió la del servidor y la comprobación con el modelo real
  (`scripts.probar_derivacion`) dio 40 de 40 en 5 corridas (EV-07), tras ajustar el prompt: trato neutro en género, no ofrecer separar y no derivar una pregunta de disponibilidad.
- **2026-11-30 — Alta de varios productos a la vez (sprint 5, pila 14).** Segunda observación de
  la presentación: subir las fotos de una en una alarga la carga de un catálogo de 14 a 20 prendas
  (el tamaño de los de M1). Decisión: una foto = un producto; hasta 20 por lote, analizadas en
  paralelo (3 a la vez, por el límite de solicitudes de la API); la propuesta de la IA se guarda
  como JSON junto a la foto pendiente (sin tabla nueva ni estado "borrador" en la base, para que el
  agente nunca ofrezca un producto sin precio); una página de revisión con una tarjeta por foto,
  donde se completa precio, tallas, colores y unidades (una variante por talla y color); se
  guardan los que tienen precio y el resto queda pendiente. Con una sola foto se mantiene el flujo
  anterior. En la tesis: RF03 ampliado, CP-32 y CP-33, 223 pruebas, manual de usuario.
- **2026-11-30 — Despliegue.** El servidor pasó de `main` (EP2) a la rama `ep4` mientras se
  revisa el PR MillerOVel/tesis#20; al integrarlo, volver el servidor a `main`.
- **2026-11-30 — Fotos en las respuestas y catálogo web (sprint 5, pila 15, RF10).** Tercera
  observación de la presentación: el agente solo describía las prendas; los compañeros pidieron que
  envíe fotos y el catálogo. Decisiones: (1) el modelo marca en la misma respuesta
  `<<FOTOS P12 P7>>` (hasta 3, en el orden en que los nombra) y `<<CATALOGO>>`, sin otra llamada
  al proveedor; (2) el motor solo acepta códigos de productos recuperados para esa consulta y con
  foto (descarta inventados o de otro negocio) y no repite fotos ya enviadas en la conversación:
  con el modelo real, este volvía a marcar a veces la foto ya enviada, así que la regla vive en el
  motor; (3) el enlace al catálogo sale de una plantilla (`catalogo.mensaje_catalogo`), nunca del
  modelo; (4) el catálogo web se genera con los productos del panel (sin subir un PDF aparte: la
  página se imprime o guarda como PDF), con pedido por WhatsApp si el negocio lo registró;
  (5) D1.3 sigue midiendo hasta que el texto está listo; las fotos las entrega el canal (navegador
  o bot), igual que el texto. Prompt v5 y migración 0007 (`mensaje.productos_mostrados`).
  Comprobación con Gemini 3.5 Flash-Lite (EV-08): marcas 40/40 en 5 corridas; la derivación con
  v5 dio 39/40 (una consulta sin dato respondida sin derivar). En la tesis: RF10, subsección
  "Fotos de los productos y catálogo web", CP-34 a CP-36, 235 pruebas, D1.1 = 10/10, cobertura
  16/17.

- **2026-12-04 — Catálogos de M1 cargados desde la plantilla.** Nuevo
  `scripts/plantilla_a_yaml.py`: convierte las hojas 3_Catalogo y 3b_Politicas de la plantilla de
  campo al YAML que carga el PMV (`datos_locales/catalogos/N1…N5/catalogo.yaml`, slug `n1`…`n5`;
  la columna "otras" va a la política `otro`) y avisa si el corpus nombra productos que no están en
  el catálogo, porque el arnés compara por nombre. Cada negocio quedó con 6 productos, 12 variantes,
  5 políticas y 14 a 16 fotos, cargados en la base local con `scripts.cargar_demo`.
- **2026-12-04 — Corpus construido y particionado.** 500 consultas reales anonimizadas de N1–N5
  (378 de texto y 122 con imagen; meta ≥ 482 y ≥ 122). De las 396 consultas de texto válidas de la
  transcripción se descartaron 18 (14 duplicadas, 2 dependían de una imagen no adjunta, 1 no era
  de preventa, 1 incompleta). Decisiones: (1) cuando la consulta no nombra el producto ("¿Sigue
  disponible?"), el texto lleva al final `[Publicación: título]`, que es lo que el vendedor ve en
  Marketplace; sin eso ni una persona podría responderla (365 de 378); (2) las respuestas de
  referencia se escriben solo con el catálogo de la plantilla (fecha de corte), no con la respuesta
  real de la tienda; (3) 20 consultas de N2 preguntan por productos de publicaciones reales que no
  están en su catálogo de la plantilla (tapetera, joggers drill, abrigos, Susy oveja): se dejan
  como consultas de producto fuera del catálogo, con respuesta de referencia "no lo tenemos" y sin
  productos esperados; miden que el agente no invente productos (limitación a declarar en la
  tesis); (4) "recomendación" tiene solo 4 consultas (1 en desarrollo): se conserva el tipo y se
  declara como limitación. Partición 20/80 estratificada por tipo, hecha una sola vez: 99 de
  desarrollo y 401 de evaluación (`datos_locales/corpus/corpus_particionado.csv` y su manifiesto).
  Falta la confirmación de las respuestas de referencia por cada dueño.
- **2026-12-04 — Calificación con juez de IA validado contra un evaluador humano (decisión A4).**
  El protocolo pedía dos evaluadores humanos independientes. Se cambió a: (1) un juez de IA
  (Claude Opus 5.5) califica todas las respuestas en un lote ciego (sin la variante, barajado con
  semilla y sin duplicados), con los criterios E1–E5 del Anexo C (`config/prompts/juez_v1.md`);
  (2) un evaluador humano califica, sin ver al juez, una muestra aleatoria de 100 filas
  estratificada por tipo de consulta; (3) el juez se acepta si κ de Cohen (1960) entre ambos es
  ≥ 0.61 (Landis y Koch, 1977); (4) en las filas de la muestra prevalece la calificación humana.
  No se consiguió un segundo evaluador humano, así que no hay κ entre humanos y el evaluador es el
  propio investigador: se declara como limitación. Resultado en el lote de selección (479 filas
  únicas de 495 respuestas): κ = 0.638 (acuerdo observado 91 %, 9 desacuerdos de 100). En los
  desacuerdos el humano fue más estricto con características que no figuran en el catálogo (por
  ejemplo, "no necesita forro") y el juez con productos de la foto no identificados.
- **2026-12-04 — Selección del modelo y de la estrategia de visión.** Subconjunto de desarrollo
  (99 consultas, 24 con imagen), 1 repetición, calificación del juez validado. Todas las variantes
  cumplen D1.3 (≤ 10 s). Resueltas (D3.1 / con imagen D3.2), tiempo medio y costo por respuesta
  (precios verificados el 4 dic): luna-fusion 89.9 % / 91.7 %, 1.79 s, S/ 0.00076; flash-lite-clip
  88.9 % / 83.3 %, 1.10 s, S/ 0.00247; flash-lite-fusion-baja 82.8 % / 58.3 %; flash-lite-descripcion
  81.8 % / 58.3 %; flash-lite-fusion 80.8 % / 58.3 %. Con el criterio de la tesis (primero D1.3,
  luego la mayor proporción de resueltas, el costo desempata) se eligió **GPT-6 Luna con
  estrategia de visión fusión** (razonamiento desactivado, temperatura 0), que además es la más
  barata y la mejor con imagen. Se pasó a `config/modelos.yaml`; `config/vision.yaml` ya tenía
  fusión. La ventaja sobre flash-lite-clip es de 1 consulta: con 99 consultas la selección no
  distingue diferencias tan pequeñas (limitación). El acierto de recuperación fue 100 % en todas
  las variantes porque cada catálogo tiene 6 productos y se recuperan 5.
- **2026-12-04 — Confirmación de las respuestas de referencia por los dueños.** Cada dueño de N1–N5
  dio su conformidad general por WhatsApp (3 dic) y revisó por llamada una muestra aleatoria de
  20 consultas estratificada por tipo (4 dic; el investigador transcribió sus respuestas en
  `datos_locales/confirmacion/muestra_N*.xlsx`). Confirmaron 89 de 100 respuestas; las 11 restantes
  se reemplazaron por la respuesta que dictó el dueño (en N1-I001 y N3-I001 cambiaron también los
  productos esperados, porque la foto mostraba otro producto). Al revisar las correcciones se
  encontró un error sistemático: varias referencias daban el precio base de un producto para una
  variante con precio propio (palazzo L negro S/ 55 en N4; blazer M beige S/ 72 en N1), y se
  corrigieron 9 más. En total cambiaron 20 referencias; la partición no cambió (mismos ids y
  misma columna `particion`). El manifiesto `.particion.json` guarda las huellas originales, las
  nuevas y la lista de consultas corregidas; los archivos previos quedan como `*_v1.csv`. Las
  consultas fuera de la muestra se confirmaron solo con la conformidad general (limitación). El
  consentimiento de los cinco dueños quedó confirmado por mensaje de WhatsApp el 4 dic
  (`datos_locales/firmas/N*_consentimiento.png`, con nombres y fotos de perfil tapados).
- **2026-12-04 — Evaluación final, calificación y prueba de carga.** Configuración congelada en la
  etiqueta `evaluacion-final` (huella `75f9f7ba…`). Con visión: 401 consultas × 5 = 2005
  respuestas, 0 errores, 1.80 s de media (DE 0.02 entre ejecuciones; p95 3.32 s; una sola respuesta
  > 10 s, 14.9 s) y S/ 0.00077 por respuesta. Sin visión: solo las 98 consultas con imagen × 5
  (`--solo-tipo imagen`; sin visión, las de texto se procesan igual). Calificación: lote ciego de
  1967 respuestas distintas de 2495, repartido en 15 bloques por negocio y calificado por
  instancias paralelas del mismo juez (Claude Opus 5.5, `juez_v1.md`). Como el procedimiento en
  paralelo no era el validado en la selección, una instancia nueva calificó a ciegas la misma
  muestra humana de 100 filas: κ = 0.797 (94 % de acuerdo; el juez original tuvo κ = 0.638). El
  investigador revisó los casos dudosos y corrigió 13 calificaciones
  (`datos_locales/juez/final/correcciones_revision.csv`): 8 respuestas a "¿me manda fotos?" que el
  juez calificó E2 sin ver las fotos que el canal adjunta (RF10; se comprobó en
  `mensaje.productos_mostrados` que se enviaron los tres shorts falda esperados) y 5 de N2-I003,
  cuyo producto esperado estaba mal registrado (la foto muestra leggings, no el polo; la consulta
  no tenía observación del dueño). El corpus no se modificó después de la corrida (su huella es la
  del `resumen.json`); la referencia corregida de N2-I003 solo se usó en el lote. Resultados:
  D3.1 = 91.6 % ± 0.7, D3.2 = 91.6 % ± 2.1, sin visión 78.6 % ± 2.5, D3.3 = 13.1 pp ± 3.1.
  Hallazgo: las consultas por productos fuera del catálogo se resolvieron en 43.3 % (el agente
  deriva al dueño en vez de decir que no se tiene, E4); sin ellas, D3.1 = 94.6 %; N2 resolvió
  61.8 % frente a 94–98 % de los demás. Prueba de carga en el servidor (`ep4`, misma huella) con
  el catálogo y las consultas de N4 (λ = 13), cargado sin cuenta del panel y borrado al terminar
  (decisión de Miller; ningún respaldo lo incluyó): A = 16 (texto), 8 (imagen) y 2 (mixto, por una
  sola respuesta de 10.35 s en el servidor en el nivel 4); D1.4 = 8.67 frente a L = 2.60;
  D1.5 = S/ 0.0029 frente a S/ 0.690 de la atención manual. La prueba no se repitió para no elegir
  el resultado. Datos en `datos_locales/evaluaciones/20261204-*_evaluacion_*` y
  `datos_locales/carga/20261204-105702/`. El Capítulo IV lee estos datos con
  `docs/herramientas/ep3_ilustrativo/reales.py`.
- **2026-12-04 — Datos reales de usabilidad (D2), juicio de expertos y ATAM (D4).** Miller confirmó
  que las filas de las hojas 7 a 8c de la plantilla provienen de sesiones reales y entregó las
  fichas en `datos_locales/firmas/fichas/` (5 de usabilidad, 5 de expertos y el acta ATAM). Se
  cotejaron con la plantilla: notas, errores, tiempos, respuestas SUS y calificaciones coinciden
  una por una; solo las fechas de la plantilla estaban mal (11–13 y 16–20 de noviembre) y se
  corrigieron con las de las fichas: usabilidad el 1 (P1, P2), 2 (P3) y 3 (P4, P5) de diciembre;
  expertos y sesión ATAM, el 1 de diciembre. Las sesiones fueron a distancia, por llamada: Miller
  leyó cada tarea y cada ítem. La "ficha firmada" de los expertos es su aceptación por WhatsApp; los
  expertos son docentes de Miller, lo que se declara como limitación. Fórmulas en
  `app/evaluacion/campo.py` (SUS, V de Aiken, D2.2–D2.4, D4.2) con pruebas. Resultados:
  D2.2 = 92 % (23/25; P2 en T3 y P5 en T2, ambos en móvil, pidieron ayuda), D2.3 = 3.0 errores,
  D2.4 = 19.0 min (solo P1, P3 y P4, que completaron todo), D2.5 = 77.0 (DE 6.9; 70–85);
  V de Aiken mínima 0.87 (componente multimodal, suficiencia y factibilidad); ATAM: cinco
  escenarios de importancia alta (RC01, RC02, RC03, RC05, RC07), todos satisfechos, D4.2 = 100 %;
  D4.3 = 5 riesgos, más 2 puntos de sensibilidad y 1 compromiso. El riesgo de límites de tasa
  (RC02) no está mitigado en el PMV (sin reintentos); se registra como tal. Se agregó el Anexo F
  con los ítems SUS aplicados y se quitó el recuadro "Nota para la revisión" del Capítulo IV.
- **2026-12-04 — Aprobaciones del asesor y redacción final.** Miller informó que el asesor aprobó
  usar el juez de IA como evaluador (decisión A4: la metodología de la 2.3.5 y el Anexo C ya lo
  describen, con su validación κ = 0.64 y la calibración κ = 0.80) y pidió incluir el Abstract
  (decisión A8). Se redactaron el resumen (con palabras clave) y el Abstract (con keywords), que caben
  en una página cada uno; babel carga `english` para el Abstract. Se agregaron el párrafo de
  resultados de la introducción, las cinco conclusiones (una por objetivo específico y la general,
  en pasado, solo con cifras del Capítulo IV) y cuatro recomendaciones nuevas, cada una con respaldo
  en los resultados o las limitaciones: ampliar la evaluación (catálogos, rubros, varios turnos,
  ventas), responder "no lo tenemos" ante productos fuera del catálogo (causa principal de E4),
  validar el formulario de variantes (R4, usabilidad), reintentos y cola ante límites de tasa (R2) y
  un segundo evaluador humano. Se precisó que en las sesiones de usabilidad el participante compartió
  su pantalla, y se pasaron a pasado los dos verbos en futuro que quedaban (1.5 y 3.6). La
  dedicatoria y el agradecimiento siguen comentados: los escribe Miller.
- **2026-12-04 — Cierre de forma y versión v1.0.** Figura nueva del panel (`fig:panel_sprint5`) con
  Avisos, la revisión del alta en lote y el catálogo web, capturadas en local con
  `docs/herramientas/capturas.py` (ahora sube tres fotos de `datos_demo/consultas_imagen` si no hay
  fotos pendientes; los dos avisos salen de consultas de prueba en el chat). La carpeta local de
  medios del negocio de demostración se había perdido y se restauró desde `datos_demo/fotos`; las
  ocho capturas anteriores se conservaron. Revisión de forma: 0 errores, 0 cuadros desbordados y 0
  flotantes demasiado grandes (se ajustaron cuatro tablas del Capítulo IV y la nota de la tabla de
  pruebas); todas las referencias se citan y todas las tablas y figuras se mencionan en el texto.
  Tiempos verbales: el método, Scrum Solo, la muestra y las técnicas de la 2.3 pasaron a pasado
  (los criterios de validación quedan en presente) y la 3.5.4 fecha el sprint 5. Se activaron la
  dedicatoria y el agradecimiento que escribió Miller, con correcciones menores de redacción. La
  etiqueta `v1.0` apunta al commit de `main` que integra este cierre. Frente a la etiqueta `evaluacion-final`,
  el código del agente y `config/` no cambiaron: solo se agregaron herramientas de evaluación
  (`app/evaluacion/campo.py`, `scripts.juez aplicar`, `--solo-tipo` en `scripts.evaluar`).
- **2026-12-04 — Pasada de estilo.** Con las reglas del humanizador para español, el cuerpo de la
  tesis (unas 55 000 palabras) casi no tiene muletillas típicas de texto generado ("cabe destacar",
  "en este sentido", "en definitiva", etc.: cero). El tic repetido era el conector "de modo que"
  (35 veces): se variaron 16 sin tocar la formulación del problema aprobada. Las conclusiones 1 a 4
  ya no cierran todas con "Se concluye que". No se cambiaron cifras, citas ni términos técnicos; el
  Capítulo IV se editó en `latex.py` y se comprobó que el generador reproduce el texto de la tesis.
- **2026-12-11 — Datos para la analítica (propuesta BI del curso).** Para un tablero de Power BI
  que se expone en clase (no es parte de la evaluación de la tesis), se agregan cuatro datos que
  la app no registraba: (1) tabla `clic_whatsapp` y ruta `/ir/whatsapp/{negocio}` que registra el
  clic y redirige a wa.me; la usan el catálogo web y, con URL pública, el enlace del aviso, que en
  el chat se muestra como «Abrir WhatsApp»; no guarda IP ni datos del cliente y no cuenta a los
  robots de vista previa (Telegram, WhatsApp); el texto del mensaje lo arma el servidor, nunca la
  dirección; (2) `aviso.resultado_venta` («vendida» o «no_vendida») con botones «Se vendió» y
  «No se vendió» en Avisos; (3) `aviso.atendido_en`; (4) `aviso.productos`, los productos cuyas
  fotos vio el cliente en la conversación. Migración 0008. Pendiente decidir si se actualiza el
  diccionario de datos y la figura entidad-relación de la tesis.

