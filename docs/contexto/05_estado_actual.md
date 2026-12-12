# Estado actual del PMV y siguientes pasos

Documento de traspaso entre sesiones de trabajo. Actualizarlo al cerrar cada sprint. Las
razones de cada decisión están en `04_historial_decisiones.md`.

**11 de diciembre de 2026 — solución BI del curso (no es de la tesis).** Rama `datos-bi`
(PR MillerOVel/tesis#23, CI en verde) desplegada en el servidor: migración 0008 (clics a WhatsApp,
venta concretada, hora de atención y productos del aviso). En `moda-demo` hay 60 conversaciones
simuladas (`ref_externa` «simulacion-…», del 14 nov al 11 dic; S/ 0.054 de API); se borran con
`python -m scripts.simular_actividad --borrar`. Propuesta BI: documento «Propuesta: solución BI de
Vende» en Claude Docs. Al integrar el PR, volver el servidor a `main`.

Última actualización: 4 de diciembre de 2026 (tarde), **los 16 indicadores tienen datos reales**
(rama `ep4`). D1 y D3 salen de la evaluación final y de la prueba de carga; D2 y D4, de las fichas
de usabilidad, de expertos y del acta ATAM (`datos_locales/firmas/fichas/`, sesiones del 1 al 3 de
diciembre), copiadas en la plantilla. Resultados: D1.3 = 1.80 s, D1.4 = 8.67, D1.5 = S/ 0.0029,
D2.2 = 92 %, D2.5 = 77.0, D3.1 = D3.2 = 91.6 %, D3.3 = 13.1 pp, V de Aiken mínima 0.87, D4.2 =
100 %, D4.3 = 5 riesgos. Capítulo IV sin valores ilustrativos; Anexo F agregado. Después, ese mismo
día: el asesor aprobó el juez de IA y el Abstract; se redactaron resumen, Abstract, el párrafo de
resultados de la introducción, conclusiones y recomendaciones, y `ep4` se integró en `main`
(PR #20). Luego se cerró la tesis: dedicatoria y agradecimiento, figura del panel con Avisos,
revisión en lote y catálogo web, revisión de forma y de tiempos verbales, y etiqueta `v1.0` en
`main`. Queda la sustentación (diapositivas y video de respaldo) y mantener el servidor encendido
mientras evalúe el jurado. Ver `06_pendientes_cierre.md`.

Antes, el mismo 4 de diciembre, **evaluación final en curso**. Corpus
M2 final: 500 consultas (122 con imagen), partición 99/401, respuestas de referencia confirmadas
por los dueños (89/100 en la muestra; 20 corregidas). Juez de IA validado contra un evaluador
humano (κ = 0.638). Selección: GPT-6 Luna con visión fusión. Configuración congelada en la
etiqueta local `evaluacion-final` (huella `75f9f7ba…`, tipo de cambio SUNAT 3.477). Corriendo:
`scripts.evaluar … --particion evaluacion --evaluacion-final` (luego `--sin-vision`), calificación
con `scripts.juez preparar final …` y `scripts.juez aplicar final --validacion-de seleccion`.
Pendientes y orden de cierre: `06_pendientes_cierre.md`.

Antes, 30 de noviembre de 2026, **derivación al dueño (RF09, sprint 5)** en la
rama `ep4` (commit 51059bc y la tesis actualizada): avisos con código y resumen, WhatsApp del
negocio con mensaje ya escrito, sección Avisos del panel con la conversación completa y Telegram
del dueño vinculado con un código de un solo uso. Pendiente: desplegar en el servidor (aplica la
migración 0006 sola al arrancar; la prueba con el modelo real ya dio 40/40 en 5 corridas, EV-07),
registrar el WhatsApp y vincular el Telegram del dueño en `moda-demo`, y capturar la pantalla de
Avisos para la Figura del panel. Hecho también: alta de varios productos a la vez (hasta 20 fotos, página de
revisión). Desplegado en el servidor desde la rama `ep4` (PR MillerOVel/tesis#20 abierto; al
integrarlo, volver el servidor a `main`). Hecho también (commit d4745d0): fotos de los productos
en las respuestas (tarjetas en el chat web, álbum en Telegram) y catálogo web público
`/catalogo/{slug}` imprimible como PDF; prompt v5, migración 0007, RF10, CP-34 a CP-36, 235
pruebas, EV-08 (fotos 40/40; derivación con v5 39/40). Con esto quedan atendidas las cuatro
observaciones de la presentación. Pendiente: desplegar d4745d0 y capturar Avisos, revisión en
lote y catálogo para la Figura del panel.

Antes, 20 de noviembre de 2026 (noche), **EP3 cerrado con datos de campo en la
sección 3.1.1**: M1 = 5 negocios (N6 descartado; entrevistas del 2 al 6 de noviembre), corpus M2 =
401 consultas de preventa de 223 conversaciones (sin duplicados; N2 venía repetido en el JSONL
principal). Datos en `datos_locales/` (plantilla Excel, `chats/` con capturas y JSONL de Gemini,
`catalogos/`, `entrevistas/`). `generar.py` ya usa los datos reales de M1 y los conteos del
corpus; el Capítulo IV sigue ilustrativo. Pendientes de datos: (1) solo 15 consultas con imagen
(3.7 %, frente a 122 requeridas): Miller pedirá historiales de WhatsApp con fotos a los mismos
negocios; (2) 389 de 401 consultas no nombran el producto (185 son "¿Sigue estando
disponible?" de Marketplace): correr `datos_locales/prompt_publicaciones.txt` en Gemini;
(3) respuestas de referencia y confirmación de los dueños; (4) catálogo de 6 productos por
negocio (los dueños tienen 14 a 20): ver si alcanza cuando lleguen las publicaciones; (5) en
pausa: límite de solicitudes y cierre del registro antes de publicar la dirección del PMV.

Antes, 20 de noviembre de 2026, **tercer avance (EP3) con datos ilustrativos**
(rama `ep3`): sección 3.1.1 y Capítulo IV completos (resultados, discusión, contrastación con
los criterios y los antecedentes, limitaciones), marcados con una nota visible de "valores
ilustrativos" al inicio del Cap. IV y la fuente "Elaboración propia con datos ilustrativos." en
cada tabla. Informe en `docs/avances/ep3_informe.pdf`. Los generadores están en
`docs/herramientas/ep3_ilustrativo/` (`generar.py` → `resultados.json` → `latex.py` → `reinsertar.py`); al llegar los datos de campo
se reemplazan los valores, se quitan la nota y la palabra "ilustrativos" y se redactan
conclusiones y recomendaciones (comentadas con `\iffalse`).

Antes: 8 de noviembre de 2026, observaciones del profesor al EP2 aplicadas
(rama `feedback-ep2`: artefacto = plataforma, PRISMA 2020, anexos A–J). Antes: 25 de
octubre de 2026, segundo avance (EP2). PMV desplegado en el VPS
(<https://vende.158-220-101-204.sslip.io>; guía en `docs/despliegue.md`). Tesis: título y
objetivo "diseñar y validar", sección 3.6 de verificación técnica (D1.1 = D1.2 = D2.1 = 100 %
y medición preliminar) e informe del avance en `docs/avances/ep2_informe.pdf`. Las mediciones
de la evaluación esperan el corpus real, las entrevistas a M1 y el nivel de pago de la API.

## Qué está hecho

| Sprint | Entregado | PR |
|---|---|---|
| 0 | Stack (Python, FastAPI, HTMX, Postgres + pgvector, Docker Compose); configuración versionada en `config/` con huella SHA-256; registro de métricas por respuesta (tiempos por etapa, tokens, costo en S/, modelo, versión); chat web; CI | MillerOVel/tesis#1 |
| 1 | Catálogo multinegocio (producto, variante, imagen, política, tono); RAG de texto con multilingual-E5 y búsqueda exacta en pgvector; precio y stock se leen vigentes al responder; panel mínimo; catálogo ficticio de demostración | MillerOVel/tesis#2 |
| 2 | Componente de visión: foto del cliente → CLIP (imagen contra fotos del catálogo) y descripción con Gemini (buscada con E5), fusionadas con RRF; estrategias `clip`, `descripcion`, `fusion`; interruptor `habilitada` (D3.3); producto desde foto en el panel; precarga de modelos; 38 fotos de catálogo y 9 consultas con imagen de prueba | MillerOVel/tesis#3 |
| 3 | Inicio de sesión y registro abierto en el panel (scrypt, sesiones en la base, CSRF); bot de Telegram (servicio aparte) y API JSON de mensajes; panel en secciones (Productos, Stock, Mi negocio, Probar) con stock rápido, búsqueda, ayudas y diseño para celular; cargador y validación del corpus, partición 20/80 estratificada y corpus sintético; adaptador GPT-4o; arnés de evaluación y selección con variantes | MillerOVel/tesis#5 |

Pruebas automatizadas: 215 al 30 de noviembre de 2026; 187 al cierre del sprint 4 (SQLite y Postgres con pgvector). No llaman a ninguna API ni
descargan modelos (proveedores y codificadores falsos); `tests/test_e5.py` usa E5 real con
`VENDE_PROBAR_E5=1`.

| Front | Sistema de diseño propio, panel con inicio e indicadores (modo oscuro, celular), chat estilo mensajería, microinteracciones y toques acogedores (mascota, fondo cálido, marcas de agua) | MillerOVel/tesis#6 |
| 4 | Indicadores D3 desde las planillas (κ de Cohen, consenso, D3.1–D3.3 por repetición); prueba de carga D1.4 con tiempos bajo carga y costo por conversación D1.5; demanda pico L = λ·W; costo de atención manual | rama `sprint-4` |
| 5 | Derivación al dueño (RF09): prompt `sistema_v4`, avisos con código, WhatsApp del negocio, sección Avisos del panel, vínculo del Telegram del dueño, interfaz `Notificador`, migración 0006 | rama `ep4` |

## Configuración vigente

- Generación y análisis de imagen: `gemini-3.5-flash-lite` (versión `3.5-flash-lite-07-2026`),
  temperatura 0. Provisional hasta la selección con el subconjunto de desarrollo del corpus real.
- Precios verificados: Gemini 3.5 Flash-Lite US$ 0.30 / 2.50 por millón de tokens de entrada /
  salida (nivel de pago); `gpt-6-luna` US$ 0.10 / 0.50 (25 oct 2026; variante `luna-fusion`,
  con razonamiento desactivado para usar temperatura 0). Tipo de cambio SBS venta S/ 3.442 (3 oct 2026). Actualizar antes de medir.
- Recuperación: E5 base, top-k 5, políticas siempre en el contexto.
- Visión: `fusion`, resolución media, CLIP ViT-B/32.
- Evaluación (`config/evaluacion.yaml`): partición 0.2 con semilla 20261004; 5 repeticiones;
  RMV S/ 1 230 y 48 h/semana para el costo manual; prueba de carga con umbral de 10 s, niveles
  1–32 y escenarios solo texto, con imagen y mixto.
- Candidatas para la selección: `config/variantes_seleccion.yaml`.

## Resultados obtenidos hasta ahora (preliminares, no son la evaluación de la tesis)

- Texto: respuestas correctas con stock, variantes agotadas y precio de variante; 1.8–2.4 s en
  el equipo del autor (generación ≈ 95 % del tiempo).
- Imagen (9 consultas, sprint 2): `descripcion` 9/9, `clip` 8/9 (7/9 respuestas correctas),
  `fusion` 9/9. `clip` cuesta la mitad y es más rápida, pero no conoce el color de la foto.
- Arnés con el corpus sintético (10 consultas de desarrollo, 1 repetición, nivel gratuito):
  `fusion` 2.37 s y S/ 0.00225 por respuesta; `clip` 1.77 s y S/ 0.00184; ambas con un
  producto esperado recuperado en 10/10. Se vio una respuesta incorrecta (la talla 36 dorada
  "agotada" en lugar de ofrecer la plateada): la calificación humana debe detectarlas.

## Pendientes abiertos (dependen de Miller)

1. **Corpus real M2** (mínimo 482 consultas, 122 con imagen), anonimizado, con respuestas de
   referencia confirmadas por el dueño y el catálogo de cada negocio cargado en el PMV. Va en
   `datos_locales/corpus/`. Validar con `scripts.corpus validar --catalogo` y particionar una
   sola vez.
2. **Clave de Gemini:** crear una nueva y borrar la expuesta **antes** de activar la
   facturación (con facturación, una clave expuesta genera cargos).
3. **Nivel de pago** de Gemini para la selección, la evaluación y la prueba de carga. No pasar
   el corpus real por el nivel gratuito (según los términos de la API, Google puede usar ese
   contenido; verificar los vigentes).
4. Opcional: `OPENAI_API_KEY` para comparar la familia GPT-4o; sin ella esas variantes se omiten.
5. Fuentes de las fotos de demostración (`datos_demo/fotos/fuentes.csv`).
6. **Datos de M1/M2 para los criterios de D1:** λ (conversaciones por hora en la hora pico), W
   (duración media de una conversación) y el tiempo de atención manual por conversación.
7. **Costo mensual del servidor** donde correrá el PMV (`infraestructura_pen_mes` en
   `config/evaluacion.yaml`), para que D1.5 incluya la infraestructura.
8. Confirmar con el asesor: horas mensuales del costo manual (208 h con 48 h/semana o 240 h) y la
   definición de "nivel atendido" de la prueba de carga (ver historial de decisiones).

## Pendientes de redacción para la versión final

- **Anexo F (SUS):** falta el texto de los 10 ítems de la versión en español validada
  (Sevilla-Gonzalez et al., 2020, Multimedia Appendix 2 de JMIR Hum Factors 7(4):e21161).
  La metodología ya cita el Anexo F.
- Punto 13 de las observaciones del EP2 (aclarar la delimitación): resuelto el 4 de diciembre (1.1.3, delimitación espacial con los cinco negocios, rubros y canales evaluados).
- Pasar a pasado los verbos en futuro de los Capítulos I y II que describen actividades aún
  no realizadas al EP2 (entrevistas, comparación final de modelos, evaluación, análisis de
  datos y juicio de expertos), cuando se hayan realizado.
- Sección 3.1.1 y Capítulo IV: estructura final hecha en el EP3; reemplazar los valores
  ilustrativos por los de campo (entrevistas a M1 del 19 al 21 de noviembre, corpus M2,
  evaluación, usabilidad, expertos) y retirar la nota del Cap. IV.
- Conclusiones y recomendaciones (semana 14), con los resultados de campo.
- Prioridad de los escenarios de calidad (Tabla de escenarios, sección 3.1): es propuesta del
  autor; ajustarla al construir el árbol de utilidad en la evaluación (D4.2).

## Cómo correrlo

```bash
cp .env.example .env            # GEMINI_API_KEY, VENDE_DEMO_CLAVE, TELEGRAM_BOT_TOKEN
docker compose up --build -d    # app, db y bot de Telegram (si hay token)
docker compose exec app python -m scripts.cargar_demo
# Panel: http://localhost:8000/panel (usuario moda-demo, clave VENDE_DEMO_CLAVE)
# Chat:  http://localhost:8000/chat/moda-demo · Telegram: /start al bot
docker compose exec app python -m scripts.evaluar datos_demo/corpus_sintetico/consultas_particionado.csv \
  --variantes config/variantes_seleccion.yaml --solo flash-lite-fusion --repeticiones 1 --pausa 8
```

Pruebas: `uv run pytest` y `uv run ruff check . && uv run ruff format --check .` (ver README).

## Lecciones prácticas

- Cada consulta con foto hace dos llamadas al modelo (análisis + respuesta): en el nivel
  gratuito usar `--pausa` en los scripts.
- El aviso "unauthenticated requests to the HF Hub" es inofensivo (descarga anónima de modelos).
- Las comparaciones de estrategias deben medir una sola ruta a la vez: por eso `clip` no mezcla
  el texto genérico del cliente en la búsqueda.
- Antes de fijar versiones de modelo o precios, verificar la documentación vigente del proveedor.
- En Windows, `git` convierte fines de línea: los CSV del corpus van con `eol=lf`
  (`.gitattributes`) para que las huellas SHA-256 del manifiesto coincidan.
- Una prueba que dependía de cuándo se liberaban objetos de la sesión de SQLAlchemy falló al
  agregar modelos: los precios ahora se redondean a céntimos también en memoria.

## Sprint 4: qué falta para cerrarlo

Las herramientas están listas y probadas; faltan las corridas, que dependen de los insumos de
arriba:

1. **Selección de modelo y estrategia** con el subconjunto de desarrollo real
   (`scripts.evaluar --variantes config/variantes_seleccion.yaml`, nivel de pago); pasar la
   ganadora a `config/` y registrar la decisión.
2. **Evaluación final** (una sola vez) con y sin visión (`--evaluacion-final`, luego
   `--sin-vision`), calificación por dos evaluadores y `scripts.indicadores` → D1.3, D3.1–D3.3.
3. **Prueba de carga** (`scripts.carga`) con λ, W y el tiempo de atención de M1/M2 → D1.4 y D1.5.
4. Exportar los resultados para el Capítulo IV.

Sprint 5 (según `03_plan_scrum_solo.md`): prueba de usabilidad con M1 (D2), juicio de expertos
(D4.1) y ATAM (D4.2, D4.3).
