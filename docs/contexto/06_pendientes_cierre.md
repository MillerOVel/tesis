# Pendientes para cerrar la tesis al 100 %

Documento de traspaso para la persona o la IA que termine la tesis. Corte: **3 de diciembre de
2026**, rama `ep4`, commit `69041fc`. Describe qué falta, en qué orden, con qué archivos y
comandos, y cómo saber que cada punto quedó terminado.

> **Regla 1 para quien lea esto:** ningún dato de campo se inventa, se estima o se "completa".
> Si un dato no existe, el punto queda bloqueado y se le pregunta a Miller. La tesis ya pasó por
> una etapa con valores ilustrativos rotulados como tales (EP3); la versión final solo admite
> datos medidos o recogidos, con su evidencia.

---

## 0. Cómo usar este documento

1. Lee primero, en este orden: `CLAUDE.md` (reglas del proyecto), `docs/contexto/05_estado_actual.md`,
   `docs/contexto/02_requisitos_pmv.md` (fórmulas y criterios: **fuente de verdad**) y este archivo.
   `04_historial_decisiones.md` explica el porqué de cada decisión; consúltalo antes de cambiar algo
   que parezca raro.
2. Los pendientes de la sección 7 están en **orden de dependencia**. Cada uno indica qué lo
   bloquea, qué hay que hacer, qué archivos toca y su criterio de terminado.
3. La sección 6 lista **riesgos de integridad de datos** que hay que resolver con Miller antes de
   usar ciertos datos de la plantilla. No la saltes.
4. Al cerrar cada bloque, actualiza `05_estado_actual.md`. Registra en `04_historial_decisiones.md`
   cada decisión nueva, porque esas entradas alimentan el Capítulo III.
5. Idioma: español (Perú). Commits pequeños, en español, con la línea de coautoría que corresponda.

---

## 1. Contexto mínimo

| Campo | Valor |
|---|---|
| Tesis | "Diseño y validación de una plataforma para la creación de agentes conversacionales de ventas personalizados con capacidades multimodales para microemprendimientos en redes sociales" |
| Grado | Bachiller en Ciencias con mención en Ingeniería de Sistemas, UNI-FIIS (la carátula dice "Trabajo de investigación") |
| Autor | Miller Joaquin Obispo Velasquez |
| Asesor | Dr. Paul Miller Tocto Inga |
| Periodo | Octubre a diciembre de 2026 |
| Tipo | Investigación tecnológica de nivel propositivo, sin hipótesis (sección 1.4.1). El artefacto es la **plataforma**: su arquitectura especifica el diseño y el PMV lo implementa |
| Objetivos | OE1 arquitectura y motor RAG (D1); OE2 personalización sin código (D2); OE3 componente multimodal (D3); OE4 validación del diseño (D4). El objetivo general se alcanza si se cumplen los criterios de las cuatro dimensiones |
| Muestras | **M1:** 5 microemprendimientos de Lima (N1–N5; N6 se descartó). **M2:** corpus de consultas de preventa. **M3:** 5 expertos |
| Repositorio | `github.com/MillerOVel/tesis` (público). Rama de trabajo `ep4`; PR MillerOVel/tesis#20 abierto contra `main` |
| Servidor | <https://vende.158-220-101-204.sslip.io> (VPS Contabo; usuario `vende`; repo en `~/tesis`). Hoy corre la rama `ep4` |
| Modelo vigente | `gemini-3.5-flash-lite` (versión `3.5-flash-lite-07-2026`), temperatura 0. Es provisional hasta la selección con el subconjunto de desarrollo |
| Alternativa | `gpt-6-luna` (variante `luna-fusion`) |
| Calendario previsto | Sprint 5 del plan: 7 al 18 de diciembre (usabilidad, expertos, ATAM y cierre). Las conclusiones van en la "semana 14" |

### 1.1 Indicadores y criterios (resumen de `02_requisitos_pmv.md`)

| Ind. | Qué mide | Criterio | Estado hoy |
|---|---|---|---|
| D1.1 | Completitud funcional de la arquitectura | — | **Real:** 100 % (10/10 RF) |
| D1.2 | Acoplamiento | — | **Real:** 100 % (7/7) |
| D1.3 | Tiempo medio de respuesta | ≤ 10 s | Ilustrativo en el Cap. IV; hay una medición preliminar real en la 3.6.8 |
| D1.4 | Conversaciones simultáneas | ≥ L = λ·W; con datos de M1, L ≈ 2.60 | Ilustrativo |
| D1.5 | Costo por conversación | < S/ 0.690 (costo manual con 208 h/mes; ver decisión A1) | Ilustrativo |
| D2.1 | Completitud del módulo de personalización | — | **Real:** 100 % |
| D2.2–D2.4 | Tareas sin ayuda, errores, tiempo | — | Ilustrativo |
| D2.5 | SUS | ≥ 68 | Ilustrativo |
| D3.1 | Consultas resueltas | ≥ 65 % | Ilustrativo |
| D3.2 | Consultas con imagen resueltas | ≥ 65 % | Ilustrativo |
| D3.3 | Ganancia frente a solo texto | > 0 pp | Ilustrativo |
| D4.1 | V de Aiken por criterio | ≥ 0.80 | Ilustrativo |
| D4.2 | Escenarios de importancia alta satisfechos | 100 % | Ilustrativo |
| D4.3 | Riesgos arquitectónicos | Sin meta; se documenta la mitigación | Ilustrativo |

Kappa de Cohen entre los dos evaluadores: ≥ 0.61 (Landis y Koch, 1977). Cada consulta se ejecuta
**5 veces** y se reportan la media y la desviación estándar.

---

## 2. Reglas que no se negocian

### 2.1 Del proyecto (`CLAUDE.md`)

- **Fórmulas:** salen de fuentes publicadas, tal como están en `02_requisitos_pmv.md`. No se
  inventan ni se modifican.
- **Partición del corpus:** 20 % desarrollo y 80 % evaluación, estratificada por tipo de consulta.
  Se particiona **una sola vez**.
- **Evaluación final:** se corre **una sola vez**, con la versión final del PMV. El arnés lo impide
  dos veces; no hay que forzarlo.
- **Configuración reproducible:** modelo, temperatura, prompts y recuperación viven en `config/`.
  Nada va "hardcodeado".
- **Datos personales (Ley N.º 29733):** no se suben al repositorio. `datos_locales/` está fuera
  del control de versiones.
  - No subir nunca `datos_locales/env_respaldo.txt` (respaldo de secretos).
  - No subir nombres reales.
- **Lenguaje de la tesis:**
  - Dentro de la tesis se escribe "PMV", nunca "MVP".
  - El texto final se lee como versión final: sin notas de borrador ni frases tipo "se cambió X".
- **Citas y formato:**
  - Todo dato, tabla o figura va citado en APA 7; los artículos, con DOI.
  - Las tablas y figuras siguen APA 7: numeración consecutiva, título en cursiva en línea aparte y
    "Nota.".
  - Toda tabla, figura y ecuación se cita en el texto (observación del profesor).
- **Fuera de alcance:** WhatsApp Business API en producción, pagos, cierre de ventas, posventa,
  logística, ajuste fino de modelos.
- **Decisiones grandes:** antes de implementar algo grande, se propone un plan corto y se espera la
  confirmación de Miller.

### 2.2 Trampas técnicas ya conocidas

- **Fines de línea en Windows:** git usa `autocrlf=true`.
  - Python `write_text` escribe CRLF en Windows: pasar siempre `newline="\n"`.
  - Los heredocs de Bash colapsan `\\` y rompen el LaTeX. Para editar `main.tex`, usar la
    herramienta de edición o scripts Python con `newline="\n"`.
- **Huella de la configuración:** hoy **difiere entre el equipo local y el servidor** (local
  `02e706…`, servidor `d6bf…`) solo por CRLF frente a LF. Ver el pendiente B5.
- **Compilación y verificación de la tesis:**
  - Se compila dentro de `docs/tesis/` con `pdflatex -interaction=nonstopmode main.tex`, 3 pasadas.
  - Luego se comprueba la ida y vuelta: `tex2md.py` → `md2tex.py` y `cmp` (debe quedar idéntico).
  - Después se copia `main.pdf` a `tesis_vista_previa.pdf`.
- **Capítulo IV y sección 3.1.1:** no se editan a mano. Se generan con
  `docs/herramientas/ep3_ilustrativo/` (`generar.py` → `resultados.json` → `latex.py` →
  `cap4.tex`/`s311.tex` → `reinsertar.py`). Si se editan a mano, la próxima regeneración borra
  los cambios.
- **Servidor:**
  - Despliegue: `ssh vende@158.220.101.204 'cd ~/tesis && docker compose -f docker-compose.yml -f docker-compose.prod.yml up -d --build'`.
  - Las migraciones se aplican solas al arrancar (van en la 0007).
- **Cuotas de la API:** cada consulta con foto hace **dos** llamadas al modelo. En el nivel gratuito
  hay que usar `--pausa`. La evaluación real **no** se corre en el nivel gratuito (términos de uso
  de datos).

---

## 3. Mapa del repositorio y de los datos

```
app/                     código del PMV (motor, visión, recuperación, canales, panel, avisos, catálogo)
app/evaluacion/          corpus.py (formato, partición), indicadores.py (κ, D3), costos.py (D1.4, D1.5)
config/                  agente.yaml, modelos.yaml, precios.yaml, recuperacion.yaml, vision.yaml,
                         evaluacion.yaml (protocolo), variantes_seleccion.yaml, prompts/sistema_v5.md
scripts/                 corpus.py, evaluar.py, indicadores.py, carga.py, cargar_demo.py, reindexar.py,
                         probar_fotos.py, probar_fotos_respuestas.py, probar_derivacion.py
tests/                   235 pruebas (233 en CI; 2 a pedido)
datos_demo/              catálogo ficticio moda-demo, corpus sintético, consultas con imagen de prueba
datos_locales/           (NO versionado) datos de campo
  plantilla_datos_campo.xlsx   hojas 1_Entrevistas … 8c_ATAM (ver sección 6)
  entrevistas/N1–N5.txt        transcripciones anonimizadas
  chats/N1–N6/                 capturas; transcripcion_chats.jsonl (+ _n2) y resúmenes
  catalogos/N1–N5/fotos/       fotos del catálogo de cada negocio (<clave>_<n>.jpg)
  prompt_publicaciones.txt     prompt para vincular "¿Sigue disponible?" con la publicación
  prompt_transcripcion_chats.txt
  firmas/                      (VACÍA: ver sección 6)
docs/contexto/           01–05 y este 06
docs/tesis/              main.tex (≈5 300 líneas, ~205 p.), tesis.md, figuras/, tesis_vista_previa.pdf
docs/herramientas/       tex2md.py, md2tex.py, capturas.py, ep3_ilustrativo/
docs/evidencias/         EV-01 (pruebas), EV-07 (derivación), EV-08 (fotos)
docs/avances/            informes EP2 y EP3
docs/guia_datos_campo.md cómo llenar cada hoja de la plantilla
```

Estructura actual de `main.tex`:
- **Páginas preliminares:**
  - Dedicatoria y agradecimiento: dentro de `\iffalse`.
  - Resumen: dentro de `\iffalse`.
  - Descriptores e índices: activos.
  - No hay Abstract.
- **Capítulos I a III:** completos.
- **Capítulo IV:** completo, pero con **valores ilustrativos**. Tiene una nota en un recuadro al
  inicio y la fuente "Elaboración propia con datos ilustrativos." en 13 tablas y figuras.
- **Conclusiones y recomendaciones:** dentro de `\iffalse`, con texto de plantilla.
- **Referencias:** activas.
- **Anexos:** A, B, C, D, E, G, H, I, J. **Falta el F (SUS).**

---

## 4. Estado actual en una línea por área

| Área | Estado |
|---|---|
| PMV | Completo y desplegado: RF01–RF10, derivación al dueño, alta en lote, fotos en las respuestas, catálogo web, chat web, Telegram, API |
| Pruebas | 235 pruebas automatizadas; 36/36 casos CP aprobados; cobertura de requisitos 94.1 %; DEF-06 abierto (se mide en D3.1) |
| Cap. I–II | Completos; observaciones del EP2 y EP3 aplicadas salvo el punto 13 (delimitación) |
| Cap. III | Completo; la 3.1.1 tiene datos reales de M1 y conteos reales del corpus |
| Cap. IV | Estructura final con valores ilustrativos |
| Conclusiones y recomendaciones | Sin redactar |
| Resumen / Abstract | Sin redactar |
| Anexo F (SUS) | No existe; la metodología ya lo cita |
| Datos de campo | Entrevistas M1: reales. Corpus M2: transcrito pero incompleto (pocas fotos, consultas sin producto, sin respuestas de referencia confirmadas). Usabilidad, SUS y expertos: hay filas llenas en la plantilla, **con dudas de origen** (sección 6) |
| Mediciones | Nada medido con el corpus real: ni selección de modelo, ni evaluación final, ni prueba de carga |

---

## 5. Valores ilustrativos que hay que reemplazar

Todos se generan en `docs/herramientas/ep3_ilustrativo/generar.py`, con semilla 20261119. Los
datos de M1 (λ, W, minutos de atención) y los conteos del corpus que usa ese script **ya son
reales**; lo demás es simulado.

| Elemento en el Cap. IV | Etiqueta | Valor ilustrativo actual | Fuente real que lo reemplaza |
|---|---|---|---|
| Selección de modelo | `tab:seleccion` | Flash-Lite fusión 81.4 %, CLIP 76.3 %, descripción 79.4 %, Luna 78.4 % | `scripts.evaluar --variantes` sobre el subconjunto de desarrollo + calificación |
| Tiempo de respuesta D1.3 | `tab:d13` | 1.37 s; etapas: imagen 1.27 s, recuperación 0.06 s, generación 1.24 s | `resumen.json` de la evaluación final |
| Prueba de carga D1.4 | `tab:carga` | 13.33 conversaciones simultáneas | `datos_locales/carga/<fecha>/resumen.json` |
| Costo D1.5 | texto y `tab:cumplimiento` | S/ 0.0090 por conversación (S/ 1.656 de modelos + S/ 0.053 de servidor, entre 189 conversaciones); "77 veces menor" | Mismo `resumen.json` de la carga |
| D3.1–D3.2 por tipo | `tab:d3`, `fig:d3` | D3.2 = 71.7 %; D3.3 = +36.7 pp | `indicadores_d3.json` (con y sin visión) |
| Tipología de errores | `tab:errores` | Simulada | Columna de criterio E1–E5 de las planillas de calificación |
| Tareas de usabilidad | `tab:tareas` | 5 de 5 en T1–T5 | Hoja `7_Usabilidad` |
| Usabilidad por participante | `tab:usabilidad` | SUS 82.0 (77.5–90.0) | Hojas `7_Usabilidad` y `7b_SUS` |
| Panel de expertos | `tab:panel` | — | Hoja `8_Expertos` |
| V de Aiken | `tab:aiken` | — | Hoja `8b_Juicio` |
| Escenarios ATAM | `tab:atam` | — | Hoja `8c_ATAM` + mediciones |
| Riesgos | `tab:riesgos` | — | Hoja `8c_ATAM` (riesgos y sensibilidades) |
| Cumplimiento | `tab:cumplimiento` | Todos "Sí" | Calculado con lo anterior |
| Respuesta a PE1–PE4 y contraste con antecedentes | Párrafos de la 4.4 | Cifras ilustrativas | Las nuevas cifras, pero **las conclusiones pueden cambiar** si algún criterio no se cumple |

---

## 6. Riesgos de integridad de datos (resolver con Miller ANTES de usarlos)

Esta sección señala inconsistencias. No afirma que los datos estén mal: dice qué debe confirmar
Miller antes de que esos datos entren a la tesis.

1. **Usabilidad, SUS, expertos y ATAM ya tienen filas llenas en la plantilla, con fechas que no
   cuadran con el resto de la documentación:**
   - Qué hay en la plantilla:
     - `7_Usabilidad`: P1–P5, del 11 al 13 de noviembre de 2026; P6 vacío.
     - `7b_SUS`: P1–P6 con respuestas.
     - `8_Expertos`: X1–X5, del 16 al 20 de noviembre, con "ficha firmada: Sí".
     - `8b_Juicio`: 9 elementos × 5 expertos.
     - `8c_ATAM`: RC01–RC07 con prioridades y riesgos.
   - Qué dice el resto de la documentación:
     - `05_estado_actual.md` y el plan dicen que la usabilidad y los expertos van en el sprint 5
       (diciembre).
     - La sección 2.3.3 de la tesis dice "en diciembre de 2026".
     - El 20 de noviembre el Cap. IV se entregó como ilustrativo, sin mencionar que esos datos
       existieran.
     - El 11 de noviembre el panel no tenía la sección Avisos (RF09), el alta en lote ni el
       catálogo web (RF10), que se hicieron el 30 de noviembre.
     - `datos_locales/firmas/` está **vacía**, aunque N1 y N4 figuran con consentimiento
       "Escrito" y los expertos con ficha firmada.
   - **Acción:** preguntar a Miller si esas filas provienen de sesiones reales y dónde están las
     fichas, las firmas o los formularios.
     - **Si son reales:** guardar la evidencia en `datos_locales/firmas/` (y las fichas de expertos
       escaneadas), ajustar en la tesis las fechas reales (2.3.3, 3.5.4, Cap. IV) y describir la
       versión del panel que se probó.
     - **Si no lo son, o no hay evidencia:** tratarlas como ejemplo, borrarlas o moverlas a otra
       hoja, y hacer las sesiones reales (pendientes H e I).
     - **Nunca** se pasan a la tesis como reales sin esa confirmación.
2. **Limitaciones del Cap. IV:** el texto dice "La prueba de usabilidad, con **seis**
   participantes", pero M1 tiene cinco negocios (P6 está vacío en la plantilla). Hay que corregirlo
   con el número real. El texto sale de `latex.py`, así que se corrige ahí.
3. **Evaluadores (`5_Evaluadores`):**
   - E1 es el investigador y E2 es el dueño de N1.
   - La hoja anota "Pendiente de decisión sobre juez de IA". El protocolo aprobado dice **dos
     evaluadores independientes humanos** (sección 2.3.5).
   - Usar un juez de IA cambiaría la metodología: requiere la decisión de Miller y del asesor, y
     actualizar la 2.3.5, el Anexo C y la 4.1.3. Sin esa decisión, se mantienen dos humanos.
   - E2 califica consultas de su propio negocio: documentarlo o excluirlo de esas consultas, como
     dice la hoja.
4. **Cifras del corpus:**
   - `resumen_transcripcion.txt` reporta 542 registros: 411 válidos y 17 de tipo imagen.
   - La tesis (3.1.1) reporta 401 consultas de 223 conversaciones, con 15 con imagen (3.7 %),
     después de quitar el N2 duplicado.
   - La cifra de la tesis es la depurada. Si se agregan consultas (pendiente C), se recalculan
     todas las cifras de la 3.1.1 desde el CSV final, no desde los resúmenes de Gemini.
5. **`05_estado_actual.md`, "Pendientes de redacción":** dice "entrevistas a M1 del 19 al 21 de
   noviembre", pero fueron del 2 al 6 de noviembre (hoja `1_Entrevistas`). Corregirlo al actualizar
   el estado.

---

## 7. Pendientes, en orden de dependencia

Leyenda: 🔒 = requiere a Miller (datos, personas, cuentas o decisiones); 🤖 = lo puede hacer una IA
con acceso al repositorio; ⚖️ = decisión metodológica con el asesor.

### A. Decisiones bloqueantes ⚖️🔒

| # | Decisión | Opciones | Dónde impacta |
|---|---|---|---|
| A1 | Horas mensuales para el costo manual | 208 h (48 h × 52 / 12; vigente en `config/evaluacion.yaml`) o 240 h | Criterio de D1.5 (S/ 0.690 con 208 h; menor con 240 h); 1.4.3, 2.3.6, Cap. IV |
| A2 | Definición de "nivel atendido" en la prueba de carga | Vigente: todas las conversaciones del nivel reciben todas sus respuestas sin error y en ≤ 10 s | D1.4; sección 3.5.4 y Cap. IV |
| A3 | Qué hacer si el corpus no llega a 482 consultas y 122 con imagen | (a) seguir recolectando; (b) reportar el margen de error real recalculando Cochran con el n obtenido, como limitación; (c) completar las consultas con imagen solo con historiales reales de WhatsApp de los mismos negocios (decisión del 20 nov) | 2.3.3, 3.1.1, 4.4.3. **Prohibido** completar con consultas sintéticas sin declararlo |
| A4 | Juez de IA como evaluador | No (protocolo actual) o sí (cambia la metodología) | 2.3.5, Anexo C, 4.1.3 |
| A5 | Prioridad final de los escenarios de calidad | Propuesta del autor en la tabla de escenarios (3.1) y en el Anexo E; se acuerda con los expertos | D4.2 |
| A6 | Punto 13 de las observaciones del EP2 (aclarar la delimitación) | Pospuesto por Miller | 1.1.3 |
| A7 | ¿Tabla de presupuesto del proyecto en la tesis? | Opcional: servidor, API, dominio, horas del investigador | Nueva tabla, probablemente en 2.3 o 3.5. Con citas de precios |
| A8 | ¿Incluir Abstract? | Verificar la guía de la FIIS o preguntar al asesor | Páginas preliminares |

### B. Infraestructura y seguridad antes de medir 🤖 + 🔒

- **B1. Integrar el PR #20 (`ep4` → `main`).** 🔒
  - Lo integra Miller; no activar la integración automática.
  - Después, volver el servidor a `main`:
    `git checkout main && git pull`, más el comando de despliegue.
  - Verificar `/salud`, que la migración esté en 0007 y que el bot corra.
- **B2. Clave de Gemini.** 🔒
  - Crear una clave nueva y **revocar la que estuvo expuesta antes** de activar la facturación.
  - Ponerla en el `.env` del servidor.
  - Fijar un **tope de gasto** en la consola del proveedor.
- **B3. Activar el nivel de pago de Gemini.** 🔒
  - Es necesario para la selección, la evaluación y la prueba de carga.
  - Si se usa Luna, configurar `OPENAI_API_KEY`.
- **B4. Actualizar los precios y el tipo de cambio** en `config/precios.yaml` el día de la medición.
  🤖 + 🔒
  - Verificar la página oficial de precios del proveedor y el tipo de cambio SBS.
  - Cambiar también `infraestructura_pen_mes` en `config/evaluacion.yaml` si cambió el tipo de
    cambio.
  - Registrarlo en el historial.
- **B5. Huella independiente del fin de línea.** 🤖 Opcional, pero recomendado antes de fijar la
  configuración final.
  - Normalizar `\r\n` → `\n` en `calcular_huella` (en `app/config.py`).
  - Agregar una prueba que compare la huella de un archivo con CRLF y con LF.
  - Así la huella publicada en la tesis coincide en cualquier equipo.
  - Alternativa: `.gitattributes` con `config/** eol=lf`.
- **B6. Límite de solicitudes y registro.** 🤖
  - Hoy no hay límite de solicitudes en la aplicación ni en Caddy, y el registro del panel está
    abierto.
  - Antes de publicar la dirección (manual de usuario, jurado):
    - Agregar un límite por IP a `/api`, `/chat`, `/panel/entrar` y `/panel/registro` (en Caddy o
      con middleware).
    - Cerrar o proteger el registro con un código de invitación configurable.
    - Agregar pruebas.
    - Agregar un caso CP nuevo en la 3.6.2 y en la matriz de trazabilidad.
- **B7. Auditoría de dependencias.** 🤖
  - Correr `uv run --with pip-audit pip-audit` (o equivalente).
  - Actualizar lo vulnerable.
  - Documentar el resultado en la 3.6.5 (seguridad, OWASP) y guardarlo como evidencia (EV-09).
- **B8. Probar el álbum de fotos en Telegram** con un cliente real (enviar "¿tienen polos negros?"
  al bot). 🔒
- **B9. README.** 🤖
  - Revisar el título "Diseño y validación…".
  - Revisar las menciones a GPT-4o (línea ~177): GPT-4o se descartó; la alternativa es GPT-6 Luna.
- **B10. Fuentes de las fotos de demostración.** 🔒🤖
  - Falta `datos_demo/fotos/fuentes.csv`, que indica de dónde viene cada foto del catálogo
    ficticio y su licencia.

**Terminado cuando:**
- El servidor corre `main` con la clave nueva, el nivel de pago y el tope de gasto.
- Los precios están verificados con fecha.
- Las pruebas pasan: `uv run pytest`, `uv run ruff check .` y `uv run ruff format --check .`.

### C. Corpus M2 completo y listo para el arnés 🔒 + 🤖

Formato exigido (`app/evaluacion/corpus.py`), CSV en UTF-8 y LF, guardado en
`datos_locales/corpus/`:

```
id, negocio, tipo_consulta, texto, ruta_imagen, respuesta_referencia, productos_esperados, particion
```

- `negocio`: el slug del negocio en el PMV.
- `tipo_consulta`: `disponibilidad`, `caracteristicas`, `precio`, `recomendacion` o `imagen`.
- `ruta_imagen`: relativa al CSV; obligatoria si y solo si el tipo es `imagen`.
- `productos_esperados`: nombres del catálogo separados por `;`. Vacío si lo correcto es decir que
  no hay ese producto.

Pasos:
- **C1. Consultas con imagen.** 🔒
  - Hoy hay 15 (3.7 %); se necesitan **122** como mínimo.
  - Miller pide a N1–N5 historiales de WhatsApp con fotos de clientes.
  - Se transcriben con `datos_locales/prompt_transcripcion_chats.txt`, que fija la anonimización y
    la codificación.
  - Las fotos con rostros o datos personales se excluyen o se recortan.
- **C2. Consultas sin producto.**
  - 389 de 401 consultas no nombran el producto; 185 son el mensaje automático de Marketplace
    "¿Sigue estando disponible?".
  - Correr `datos_locales/prompt_publicaciones.txt` (en Gemini, con las capturas) para vincular
    cada una con la publicación y, así, con el producto.
  - Las que no se puedan vincular se excluyen y se documenta cuántas.
- **C3. Construir el CSV del corpus.** 🤖
  - A partir de `transcripcion_chats.jsonl` (+ `_n2`): excluir `excluida = true`, depurar los
    duplicados y mapear los tipos.
  - Copiar las imágenes a `datos_locales/corpus/imagenes/`.
  - Escribir un script reproducible, por ejemplo `scripts/construir_corpus.py`, que lea de
    `datos_locales` y no suba datos; agregar pruebas con datos ficticios.
  - El tipo `otro` no entra al corpus de preventa.
- **C4. Respuestas de referencia.** 🤖 + 🔒
  - Escribirlas desde el catálogo vigente a la **fecha de corte** de cada negocio (hoja
    `3b_Politicas`, columna `fecha_corte_catalogo`).
  - Cada dueño las confirma (columna `confirmado_por_dueno` en la hoja `2_Corpus`).
  - Sin confirmación, la consulta no entra a la evaluación, o se declara como limitación (decisión
    A3).
- **C5. Validar:** `uv run python -m scripts.corpus validar datos_locales/corpus/corpus.csv --catalogo`.
  Requiere que los catálogos ya estén cargados (pendiente D).
- **C6. Particionar UNA vez:**
  `uv run python -m scripts.corpus particionar datos_locales/corpus/corpus.csv`.
  - Genera `corpus_particionado.csv` y el manifiesto `.particion.json`, con la semilla 20261004 y
    las huellas.
  - No se rehace la partición: si hay que agregar consultas, se agregan **antes** de este paso.
- **C7. Actualizar la sección 3.1.1** con las cifras finales: composición del corpus y muestra por
  tipo.
  - Las cifras salen de `generar.py`, de la parte de datos reales, recalculadas desde el CSV.
  - Revisar en la 2.3.3 el cálculo de Cochran y el texto "debía reunir al menos 482…" según la
    decisión A3.

**Terminado cuando:**
- Existe `corpus_particionado.csv` validado contra el catálogo, con su manifiesto.
- La 3.1.1 refleja sus cifras.
- La decisión sobre el tamaño de la muestra está documentada.

### D. Catálogos reales de N1–N5 en el PMV 🤖 + 🔒

- **D1. Convertir los catálogos a YAML.** 🤖
  - Fuentes: las hojas `3_Catalogo` (6 productos por negocio, 12 variantes por negocio) y
    `3b_Politicas` (tono, envío, horario, pago, cambios y otras).
  - Formato de destino: el de `datos_demo/tienda_ropa.yaml`.
  - **No existe un conversor:** hay que escribirlo, por ejemplo `scripts/plantilla_a_yaml.py`, con
    sus pruebas.
  - Nombres de negocio ficticios: "Tienda N1"…
  - Fotos: `datos_locales/catalogos/N*/fotos/<clave>_<n>.jpg`.
  - El precio por mayor se registra como política del negocio (decisión del 20 nov).
- **D2. Cargarlos en el servidor**, con `scripts.cargar_demo <yaml> --fotos <carpeta>` o un script
  equivalente.
  - Hay que crear una cuenta de panel por negocio solo si se usará en la usabilidad.
  - **Los datos reales no se suben al repositorio:** se copian al servidor por `scp` a una carpeta
    fuera del repositorio.
- **D3. Revisar que el tamaño del catálogo alcance.**
  - Cada negocio tiene 6 productos cargados, pero los dueños tienen de 14 a 20.
  - Si las consultas vinculadas en C2 nombran productos que no están entre los 6, hay dos opciones:
    - agregar esos productos (preferible);
    - o marcar que la respuesta correcta es "no lo tenemos", lo que distorsiona la medición.
  - Decidirlo con Miller.

**Terminado cuando:** los slugs de N1–N5 existen en el PMV, con sus productos indexados (E5 y CLIP),
y `corpus validar --catalogo` no da errores.

### E. Selección del modelo y de la estrategia de visión (subconjunto de desarrollo) 🤖 + 🔒

- **E1. Correr la selección.** Comando:
  `uv run python -m scripts.evaluar datos_locales/corpus/corpus_particionado.csv --variantes config/variantes_seleccion.yaml`.
  - Variantes disponibles: `flash-lite-fusion`, `flash-lite-clip`, `flash-lite-descripcion`,
    `flash-lite-fusion-baja` y `luna-fusion`.
  - Por defecto usa la partición de desarrollo.
  - Para la selección basta 1 repetición, como en el Cap. IV ilustrativo; si hay presupuesto, más.
  - Correr en el servidor o en un equipo con E5 y CLIP, en el nivel de pago.
- **E2. Calificar.** Dos evaluadores llenan `calificacion_evaluador1.csv` y
  `calificacion_evaluador2.csv`: 1 = correcta, 0 = incorrecta, con los criterios del Anexo C.
  - Luego: `uv run python -m scripts.indicadores <carpeta>`.
  - Si hay desacuerdos, se resuelven por consenso en `consenso.csv`.
- **E3. Elegir la combinación.** Criterio de la tesis: primero, cumplir D1.3 ≤ 10 s; luego, la
  mayor proporción de resueltas; el costo desempata.
  - Pasar la combinación ganadora a `config/` (modelo, versión y estrategia).
  - Se pueden ajustar las instrucciones y la recuperación **solo con el subconjunto de
    desarrollo**: el prompt vigente es `sistema_v5.md`; si cambia, crear `sistema_v6.md`.
  - Anotar la huella final.
  - Registrar la decisión en el historial.
- **E4. Hacer un commit con la configuración congelada.**
  - A partir de aquí, **no se toca** el código del motor, la visión, la recuperación ni `config/`
    hasta terminar la evaluación final.
  - Etiqueta sugerida: `evaluacion-final` sobre ese commit.

### F. Evaluación final: D1.3 y D3.1–D3.3 (UNA sola vez) 🤖 + 🔒

- **F1. Corrida con visión:**
  `uv run python -m scripts.evaluar datos_locales/corpus/corpus_particionado.csv --particion evaluacion --evaluacion-final`.
  - Son 5 repeticiones por consulta. Con ≈ 321 consultas de evaluación, son unas 1 600 respuestas
    y ≈ S/ 3.5 en modelos (estimación).
- **F2. Corrida sin visión** (D3.3), con el mismo comando más `--sin-vision`.
  - Basta con las consultas con imagen, pero el arnés corre lo que se le pase: revisar las opciones.
- **F3. Calificación independiente** de ambas corridas por E1 y E2.
  - Calcular el κ de Cohen; debe ser ≥ 0.61. Si no se alcanza, se recalibra con los criterios del
    Anexo C y se documenta, **sin volver a ejecutar el PMV**.
  - Resolver los desacuerdos por consenso.
- **F4. Indicadores:**
  `uv run python -m scripts.indicadores <carpeta_con_vision> --sin-vision <carpeta_sin_vision>`,
  que escribe `indicadores_d3.json`.
- **F5. Tipología de las respuestas incorrectas** (E1–E5 del Anexo C), para `tab:errores`.
- **F6. DEF-06** (talla 36 dorada y plateada): con el resultado real, cerrarlo o dejarlo abierto
  en la tabla de defectos de la 3.6.4, citando la evidencia.

**Terminado cuando:** existen `resumen.json` e `indicadores_d3.json` de ambas corridas, el κ está
reportado y las planillas calificadas están archivadas en `datos_locales/evaluaciones/`.

### G. Prueba de carga: D1.4 y D1.5 🤖 + 🔒

- **G1. Correr la prueba.** Comando:
  `uv run python -m scripts.carga datos_locales/corpus/corpus_particionado.csv --url https://vende.158-220-101-204.sslip.io --negocio <slug> --llegadas-hora 13 --duracion-min 12 --minutos-atencion 7.0`.
  - **Datos de M1 que usa:**
    - λ = 13: el máximo de la hora pico, de N4.
    - W = 12: media de 12, 14, 11, 10 y 13 min.
    - Atención = 7.0: media de 7.5, 8, 6.5, 6 y 7 min.
    - Verificar los tres con `generar.py`, que hoy calcula `lam`, `w_min` y `t_manual`.
    - L = λ·W/60 ≈ 2.60 conversaciones.
  - **Niveles:** 1, 2, 4, 8, 16 y 32; escenarios solo texto, con imagen y mixto
    (`config/evaluacion.yaml`).
  - Correrla con el canal de carga y en el nivel de pago.
  - Revisar los límites de solicitudes por minuto del proveedor: si cortan la prueba, se documenta
    como riesgo (RC02).
- **G2. Resultados:** D1.4 (mayor nivel atendido, promedio de los escenarios) y D1.5 (costo de
  modelos + servidor prorrateado ÷ conversaciones atendidas), comparado con el costo manual según
  la decisión A1.
- **G3. Archivar** `respuestas.csv` y `resumen.json` en `datos_locales/carga/<fecha>/`.

### H. Prueba de usabilidad: D2.2–D2.5 🔒 (después de resolver la sección 6.1)

- **H1. Anexo F**, que es requisito de la prueba.
  - Conseguir el texto de los 10 ítems de la versión en español validada: Sevilla-Gonzalez et al.
    (2020), *JMIR Human Factors*, 7(4), e21161, Multimedia Appendix 2.
  - JMIR publica con licencia CC BY 4.0: se puede reproducir con la cita.
  - Insertar `\anexo{F}{Cuestionario SUS…}` entre los anexos E y G, con una tabla APA.
  - La referencia ya está en la lista (Sevilla-Gonzalez…).
- **H2. Sesiones con los 5 dueños**, en el panel real, con el negocio de cada uno o uno de prueba.
  - Tareas T1–T5 de la hoja `7_Usabilidad`:
    - T1: registrar el negocio.
    - T2: agregar un producto desde una foto.
    - T3: registrar variantes y stock.
    - T4: configurar políticas y tono.
    - T5: probar el asistente.
  - Sin ayuda; se cronometra y se registran los errores.
  - Al final, el SUS (hoja `7b_SUS`).
  - Guardar el consentimiento en `datos_locales/firmas/`.
  - Decidir si se agrega una tarea para el alta en lote o para Avisos. Hacerlo **antes** de las
    sesiones, y actualizar la tabla de tareas y el Anexo C o el que corresponda.
- **H3. Calcular D2.2** (% de tareas completadas sin ayuda), **D2.3** (errores medios por
  participante), **D2.4** (tiempo medio) y **D2.5** (media del SUS con su desviación estándar).
  - El α de Cronbach de M1 se reporta solo como referencia (decisión del 8 nov).

### I. Juicio de expertos (D4.1) y ATAM (D4.2, D4.3) 🔒 (después de resolver la sección 6.1)

- **I1. Fichas del Anexo D a los 5 expertos de M3.**
  - Valoran pertinencia, coherencia, suficiencia y factibilidad del **diseño**: los expertos
    validan el diseño, no el funcionamiento (observación del profesor).
  - Se guardan las fichas firmadas.
  - Sus datos personales no se publican: en la tesis van solo formación, especialidad y años.
- **I2. V de Aiken por elemento y criterio:** V = S / [n(c − 1)], con n = expertos y c = 4. El
  criterio es ≥ 0.80. La hoja `8b_Juicio` ya trae la fórmula.
- **I3. ATAM.**
  - Acordar la prioridad de RC01–RC07 (decisión A5).
  - Marcar cada escenario de importancia alta como satisfecho o no, **con las mediciones de F y G**:
    por ejemplo, RC01 con D1.3, RC02 con D1.4 y RC03 con D1.5.
  - Calcular D4.2.
  - Listar los riesgos y sensibilidades con su mitigación (D4.3).

### J. Reemplazo del Capítulo IV con los datos reales 🤖

- **J1. Crear el generador real.**
  - Crear `docs/herramientas/cap4_final/`, copiando `ep3_ilustrativo/` (o adaptándolo), con un
    `generar.py` que **lea** los resultados en lugar de simularlos:
    - `datos_locales/evaluaciones/<variante>/resumen.json` y la calificación;
    - `indicadores_d3.json`;
    - `datos_locales/carga/<fecha>/resumen.json`;
    - la plantilla (`7_Usabilidad`, `7b_SUS`, `8_Expertos`, `8b_Juicio`, `8c_ATAM`), con openpyxl;
    - el corpus particionado, para la 3.1.1.
  - Usar las funciones de `app/evaluacion/indicadores.py` y `costos.py`: **no** reimplementar las
    fórmulas.
  - Salida: `resultados.json`, que no se versiona si contiene datos sensibles.
- **J2. Ajustar `latex.py`.**
  - Quitar el recuadro "Nota para la revisión del tercer avance".
  - Cambiar "Elaboración propia con datos ilustrativos." por "Elaboración propia." en todas las
    tablas y figuras: hoy hay 13 apariciones.
  - Corregir "seis participantes" por el número real.
  - **Redactar los párrafos según los resultados:** si un criterio no se cumple, la tabla de
    cumplimiento dice "No" y la discusión lo explica. No se fuerzan los "Sí".
- **J3. Insertar y compilar.**
  - `reinsertar.py` reemplaza la 3.1.1 y el Cap. IV hasta "La revisión de la literatura que
    sustenta…".
  - Compilar 3 veces, verificar la ida y vuelta, copiar a la vista previa.
- **J4. Discusión (4.4.2).**
  - Mantener el contraste con Jadav (2025, 1.9 s), Vy et al. (2025, 65 %), Balachandran y Masum
    (2025a) y las plataformas SUS (Vu et al., 2026, 79.7; Quiles et al., 2026, 83.57; Conrardy et
    al., 2026, 92.50/78.75), con las cifras nuevas.
  - No agregar comparaciones sin cita.
- **J5. Limitaciones (4.4.3).**
  - Agregar las reales: tamaño del subconjunto con imagen (decisión A3), catálogo de 6 productos,
    fechas de las sesiones y versión del panel probada.
  - Si se usó un juez de IA, declararlo.

**Terminado cuando:** `grep -n "ilustrativ" docs/tesis/main.tex` no devuelve nada en el Cap. IV ni
en la 3.1.1, y todas las cifras del capítulo salen de archivos de resultados archivados.

### K. Redacción final 🤖 (con revisión de Miller)

- **K1. Conclusiones** (quitar el `\iffalse` de la línea ~4117).
  - Cinco conclusiones, una por objetivo: OE1, OE2, OE3, OE4 y el general.
  - Cada una responde su problema específico con las cifras del Cap. IV y su criterio, sin datos
    nuevos ni citas nuevas.
  - Redacción en pasado.
- **K2. Recomendaciones.**
  - La primera ya está: PRISMA 2020 completo.
  - Otras posibles, solo si salen de los resultados o las limitaciones:
    - ampliar la evaluación a otros rubros y a catálogos más grandes;
    - WhatsApp Business API en producción;
    - evaluación multiturno;
    - medir el efecto en las ventas;
    - mitigar los riesgos de D4.3;
    - límites de tasa del proveedor.
  - Ninguna recomendación sin respaldo en el texto.
- **K3. Resumen** (quitar el `\iffalse` de la línea ~400).
  - Entre 250 y 300 palabras: problema, objetivo, método (investigación tecnológica, Scrum Solo,
    PMV), muestras, resultados principales con cifras y conclusión.
  - Agregar palabras clave coherentes con los descriptores temáticos.
  - **Abstract** en inglés si la decisión A8 lo exige.
- **K4. Introducción.**
  - Agregar el párrafo de resultados (pendiente desde el EP3: "resultados en la introducción").
  - La introducción ya describe el propósito, la metodología y los capítulos.
- **K5. Verbos.**
  - Pasar a pasado las actividades ya realizadas en los Cap. I y II, y en la 2.3: entrevistas,
    selección de modelos, evaluación, análisis y juicio de expertos.
  - Los criterios de validación quedan en presente.
  - Corregir las fechas: la 2.3.3 dice "en diciembre de 2026" para la usabilidad y los expertos;
    debe decir la fecha real.
- **K6. Sección 3.5.4 (Scrum Solo).**
  - Completar el sprint 5 con lo realmente hecho: usabilidad, expertos, ATAM, evaluación y carga.
  - Agregar las fechas, los incrementos, el número de pruebas, los commits y las evidencias.
  - Si se agregan funciones, la pila crece (hoy hay 15 ítems).
- **K7. Sección 3.6.**
  - Si cambia el código (B5, B6, B7, C3, D1), regenerar EV-01 (pruebas) y actualizar la tabla de
    pruebas: hoy dice 235/233, con 12 en "Fotos y catálogo web".
  - Actualizar los casos CP y la matriz de trazabilidad.
  - Actualizar la cobertura (16/17 = 94.1 %).
  - Actualizar la seguridad (B6, B7).
  - Si se miden D1.3 y D1.5 reales, revisar que la medición preliminar de la 3.6.8 no contradiga
    al Cap. IV: se presenta como preliminar.
- **K8. Figura del panel (`fig:panel`).**
  - Capturar las pantallas de Avisos, la revisión en lote y el catálogo web.
  - Herramienta: `uv run --group embeddings python docs/herramientas/capturas.py --url <url> --negocio moda-demo`.
    Requiere la aplicación corriendo y `VENDE_DEMO_CLAVE`.
  - Guardar en `docs/tesis/figuras/` y actualizar las subfiguras (a, b, …) y su nota.
- **K9. Anexos.**
  - Agregar el F (pendiente H1).
  - Revisar el I (manual de usuario: la URL y "disponible durante el periodo de evaluación") y el
    J (manual técnico: etiqueta `v1.0`, comandos).
  - Si se agrega un anexo K con el repositorio, citarlo en el texto; hoy el repositorio se cita en
    el Anexo J.
- **K10. Dedicatoria y agradecimiento** (quitar el `\iffalse` de la línea ~379).
  - Los escribe Miller; una IA no inventa el contenido personal.
  - Mencionar a evaluadores o expertos por nombre solo con su autorización.
- **K11. Tabla de presupuesto**, si la decisión A7 es sí.
  - Recursos y montos con fuente:
    - VPS: US$ 9.00 al mes ≈ S/ 30.98.
    - Modelos: costo medido real.
    - Dominio, TLS, Telegram y GitHub: S/ 0.
    - Horas del investigador, si se valorizan, con la fuente del costo por hora.
  - Tipo de cambio SBS con fecha.
- **K12. Punto 13 del EP2** (delimitación), según la decisión A6.

### L. Revisión de forma 🤖

- **L1. APA 7.**
  - Toda cita en el texto debe estar en las referencias y viceversa.
  - Las referencias nuevas (por ejemplo, el ítem F) llevan DOI.
  - Los 67 DOI se verificaron el 20 nov; verificar solo los nuevos.
- **L2. Tablas, figuras y ecuaciones.**
  - Numeración consecutiva.
  - Todas citadas en el texto.
  - "Nota." con la fuente.
  - Sin tablas que se salgan del margen. Revisar el log: `Overfull \hbox` grandes.
- **L3. Formato.**
  - "PMV", nunca "MVP": `grep -n "MVP" docs/tesis/main.tex` debe salir vacío fuera de comentarios.
  - Sin `\pendiente{`.
  - Sin "ilustrativo".
  - Sin "se cambió", "nota para la revisión" ni "borrador".
- **L4. Revisión de estilo.**
  - El profesor reporta el porcentaje de IA detectado; se vio "IA 76 %" en la retroalimentación a
    otro tesista.
  - Pasar la prosa nueva por una revisión de estilo: frases directas, sin muletillas, sin listas
    infladas.
  - El humanizador no se ha corrido sobre la prosa del sprint 5 (secciones 3.2.7 y 3.2.8, y las
    viñetas del panel).
  - Hacerlo **sin** cambiar cifras, citas ni términos técnicos.
  - Usar la ida y vuelta: `tex2md.py` → editar `tesis.md` → `md2tex.py`.
- **L5. Compilación final.**
  - 0 errores, 0 referencias indefinidas (`??`) y 0 citas rotas.
  - Índices actualizados.
  - Páginas preliminares en romanos.
  - Carátula según la guía del aula virtual (ya aplicada).

### M. Cierre del repositorio 🤖 + 🔒

- **M1.** Integrar a `main` todo lo de B–L, mediante uno o varios PR; Miller los integra.
- **M2.** Hacer el commit final y crear la etiqueta **`v1.0`**, que el Anexo J cita como versión
  evaluada. Debe apuntar al código con el que se corrió la evaluación final (E4) o a uno posterior
  sin cambios funcionales: si hay diferencias, explicarlas en el Anexo J.
- **M3.** Actualizar `05_estado_actual.md` (todo cerrado) y `04_historial_decisiones.md` (todas
  las decisiones de A a L).
- **M4.** Regenerar las evidencias:
  - EV-01: pruebas con el commit final.
  - EV-09: pip-audit, si se hace.
  - Las corridas reales se citan en la tesis sin subir datos personales.
- **M5.** Confirmar que el repositorio público no contiene `datos_locales/`, `.env`, claves ni
  nombres reales: revisar el historial con los patrones de claves, como se hizo el 28 nov.
- **M6.** Mantener el servidor disponible durante la evaluación del jurado. La cuenta de
  demostración se entrega por separado y nunca se publica la clave.

### N. Sustentación 🔒 + 🤖

- **N1.** Diapositivas: problema, objetivos, método, arquitectura, PMV en vivo, resultados por
  dimensión, conclusiones y limitaciones.
- **N2.** Video de respaldo de la demostración: panel, alta por foto, chat con foto del cliente,
  derivación, catálogo y Telegram.
- **N3.** Informe del avance final, si el curso lo pide (los anteriores están en `docs/avances/`).

---

## 8. Ruta crítica y cronograma sugerido

Es solo una propuesta; Miller y el asesor fijan las fechas.

```
A (decisiones) ─┬─> B (infra) ──> D (catálogos) ──> C5–C6 (validar y particionar) ──> E (selección)
                │                                                                      │
                └─> C1–C4 (corpus) ────────────────────────────────────────────────────┘
E ──> E4 (congelar) ──> F (evaluación final) ──┐
                   └──> G (carga) ─────────────┼──> I3 (ATAM con mediciones) ──> J (Cap. IV) ──> K (redacción) ──> L ──> M ──> N
H1 (Anexo F) ──> H (usabilidad) ───────────────┤
I1–I2 (expertos) ──────────────────────────────┘
```

| Semana | Bloques |
|---|---|
| 3–6 dic | A, B, C1–C2 (pedidos a los dueños), D1, H1, C3 |
| 7–11 dic | C4–C6, D2–D3, E, H2 (sesiones), I1 (fichas) |
| 12–16 dic | F, G, I2–I3, J |
| 17–20 dic | K, L, M; sustentación (N) según el calendario del curso |

H e I no dependen del corpus: pueden avanzar en paralelo desde ya. El cuello de botella es C1
(fotos de WhatsApp) y C4 (confirmación de los dueños).

---

## 9. Lista de verificación final (definición de terminado)

- [ ] Ninguna aparición de "ilustrativ", `\pendiente{`, "Nota para la revisión", "MVP" ni texto de
      plantilla ("Conclusión referida…", "Recomendación 2.").
- [ ] Los 16 indicadores tienen un valor medido, su fuente archivada y su veredicto frente al
      criterio en `tab:cumplimiento`.
- [ ] El κ ≥ 0.61 está reportado, o se explica si no se alcanzó.
- [ ] D1.3 con media y desviación estándar de 5 ejecuciones; D3.x con media y desviación estándar
      entre ejecuciones.
- [ ] Partición hecha una vez: el manifiesto `.particion.json` existe y su huella está citada.
- [ ] Evaluación final ejecutada una vez, con la huella de la configuración citada en la tesis.
- [ ] El tamaño del corpus coincide con la 2.3.3, o la diferencia está justificada en la 2.3.3 y
      la 4.4.3.
- [ ] El Anexo F existe y la 2.3.5 lo cita; los anexos van de la A a la J (o la K) sin saltos.
- [ ] Resumen (y Abstract, si corresponde), conclusiones (5), recomendaciones, dedicatoria y
      agradecimiento: activos y escritos.
- [ ] Introducción con el párrafo de resultados.
- [ ] Fechas reales en la 2.3.3, la 3.5.4 y el Cap. IV.
- [ ] Figura del panel con Avisos, revisión en lote y catálogo.
- [ ] Compila en 3 pasadas sin errores ni `??`; la ida y vuelta tex↔md da idéntico;
      `tesis_vista_previa.pdf` está actualizado.
- [ ] `uv run pytest` y `ruff` pasan; EV-01 regenerada con el commit final.
- [ ] `main` actualizado; etiqueta `v1.0`; el servidor corre `main`; README al día.
- [ ] `05_estado_actual.md` y `04_historial_decisiones.md` al día.
- [ ] Ningún dato personal en el repositorio; evidencias de consentimiento en `datos_locales/firmas/`.

---

## 10. Referencia rápida de costos (para D1.5 y una posible tabla de presupuesto)

| Concepto | Valor | Fuente |
|---|---|---|
| Gemini 3.5 Flash-Lite | US$ 0.30 por millón de tokens de entrada; US$ 2.50 por millón de salida | Precios oficiales, 3 oct 2026 (volver a verificar) |
| GPT-6 Luna | US$ 0.10 / 0.50 | Precios oficiales, 25 oct 2026 |
| Tipo de cambio | S/ 3.442 por dólar | SBS, 3 oct 2026 (actualizar) |
| VPS | US$ 9.00 al mes ≈ S/ 30.98 | Pedido a Contabo, 25 oct 2026 |
| Dominio, TLS, Telegram, GitHub | S/ 0 | sslip.io, Let's Encrypt (Caddy), API de bots, plan gratuito |
| Respuesta medida (Gemini) | ≈ S/ 0.0022; 1 291 tokens de entrada y 100 de salida; 1.45 s | 3.6.8, 25 oct 2026 (preliminar) |
| Respuesta medida (Luna) | ≈ S/ 0.00054; 2.15 s | 3.6.8 (preliminar) |
| Costo manual por conversación | S/ 0.690 = (1 230 / 208) × 7.0 / 60 | RMV (D. S. 015-2026-TR), jornada de 48 h y M1 |

Las funciones del sprint 5 no agregan llamadas al modelo:
- La derivación y las marcas de fotos y catálogo viajan en la misma respuesta.
- El envío de fotos y avisos no tiene costo de modelo.
