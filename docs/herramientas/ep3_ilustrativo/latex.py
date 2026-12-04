"""Genera la sección 3.1.1 y el Capítulo IV del EP3 a partir de resultados.json."""

import json
import math
import sys
from pathlib import Path

AQUI = Path(__file__).parent
R = json.loads((AQUI / "resultados.json").read_text(encoding="utf-8"))
FUENTE = "Elaboración propia con datos ilustrativos."
NOMBRE_TIPO = {"disponibilidad": "Disponibilidad", "caracteristicas": "Características", "precio": "Precio",
               "recomendacion": "Recomendación", "imagen": "Consulta con imagen"}
TIPOS = list(NOMBRE_TIPO)
PALABRA = {1: "una", 2: "dos", 3: "tres", 4: "cuatro", 5: "cinco", 6: "seis", 7: "siete", 8: "ocho"}


def p(x, d=1):
    """Porcentaje con el formato de la tesis."""
    return f"{x:.{d}f}\\,\\%"


def n(x, d=2):
    return f"{x:.{d}f}"


def tabla(caption, label, colspec, cabecera, filas, nota, tam="\\small", fuente=FUENTE):
    cuerpo = "\n".join(" & ".join(f) + " \\\\" for f in filas)
    return f"""\\begin{{table}}[!htbp]
\\centering
\\caption{{{caption}}}
\\label{{{label}}}
\\setstretch{{1.0}}{tam}\\setlength{{\\tabcolsep}}{{4pt}}
\\begin{{tabular}}{{{colspec}}}
\\hline
{" & ".join(f"\\textbf{{{c}}}" for c in cabecera)} \\\\
\\hline
{cuerpo}
\\hline
\\end{{tabular}}
\\notatab{{{nota}}}{{{fuente}}}
\\end{{table}}
"""


L = lambda w: f">{{\\raggedright\\arraybackslash}}p{{{w}cm}}"  # noqa: E731
C = lambda w: f">{{\\centering\\arraybackslash}}p{{{w}cm}}"  # noqa: E731

# ============================== 3.1.1 (DATOS DE CAMPO) ===================================
neg = R["negocios"]
cor = R["corpus"]
det = R["corpus_detalle"]
PROPIA = "Elaboración propia."
s311 = []
s311.append(r"""\subsection{Caracterización del proceso actual de atención}
\label{subsec:caracterizacion}

Se entrevistó a los dueños de cinco microemprendimientos de Lima Metropolitana que venden ropa de mujer, ropa infantil y peluches por Facebook Marketplace y WhatsApp (M1), con la guía del Anexo~A. Las entrevistas se realizaron entre el 2 y el 6 de noviembre de 2026, de forma presencial o por videollamada, y duraron entre 38 y 55 minutos. Todos los participantes dieron su consentimiento informado, por escrito o de forma verbal grabada, y autorizaron la grabación; sus respuestas se registraron en apuntes estructurados según los bloques de la guía. Un sexto negocio, previsto inicialmente, no completó la entrevista y se excluyó del estudio. La Tabla~\ref{tab:entrevistados} resume el perfil de cada negocio y los datos de atención que alimentan los criterios de D1.
""")
filas = [[c, rubro, can, str(d), str(lam), str(w), n(t, 1), f"{pf}\\,\\%"] for c, rubro, can, d, lam, w, t, pf in neg]
s311.append(tabla("Perfil de los microemprendimientos entrevistados (M1)", "tab:entrevistados",
                  f"{L(0.8)} {L(2.1)} {L(2.3)} {C(1.6)} {C(0.8)} {C(0.8)} {C(1.5)} {C(1.2)}",
                  ["Cód.", "Rubro", "Canales de venta", "Conv./día", "$\\lambda$", "$W$", "Atención", "Con foto"],
                  filas,
                  "Conv./día = conversaciones nuevas de clientes en un día normal; $\\lambda$ = conversaciones nuevas en la hora de mayor demanda; $W$ = duración media de una conversación, en minutos; Atención = minutos que el dueño dedica a responder una conversación; Con foto = porcentaje de conversaciones en las que, según el dueño, el cliente envía una fotografía. Los valores son los que informó cada dueño en la entrevista.",
                  tam="\\footnotesize", fuente=PROPIA))
s311.append(f"""Los negocios reciben entre {min(x[3] for x in neg)} y {max(x[3] for x in neg)} conversaciones nuevas al día, y en cuatro de ellos una sola persona responde los mensajes, además de confeccionar las prendas o repartir los pedidos. La mayor demanda la registró el negocio N4, con $\\lambda = {R['lambda']}$ conversaciones por hora, entre el jueves y el sábado por la noche; la duración media de una conversación es $W = {n(R['w_min'], 1)}$ minutos y el dueño dedica, en promedio, {n(R['t_manual_min'], 1)} minutos a atender cada una. Todos venden por Facebook Marketplace, donde el cliente llega desde la publicación de un producto, y cierran la venta por WhatsApp.
""")
s311.append(r"""La Figura~\ref{fig:bpmn} modela el proceso actual de atención con la notación BPMN 2.0 (Object Management Group [OMG], 2011), a partir de lo que relataron los dueños. El proceso depende de que el dueño esté libre para leer los mensajes: mientras confecciona, reparte o atiende a otro cliente, las consultas esperan, y cada respuesta exige revisar a mano el stock en la galería del celular, en notas o en el taller.

\begin{figure}[!htbp]
\centering
\caption{Proceso actual de atención de una consulta de preventa (BPMN)}
\label{fig:bpmn}
\begin{tikzpicture}[
  font=\sffamily\scriptsize,
  every node/.append style={execute at begin node={\hyphenpenalty=10000\exhyphenpenalty=10000}},
  tarea/.style={draw=black!70, fill=white, rounded corners=3pt, text width=19mm, minimum height=12mm,
                align=center, inner sep=2pt, line width=0.6pt},
  inicio/.style={circle, draw=black!70, line width=0.6pt, minimum size=5mm, fill=white},
  intermedio/.style={circle, draw=black!70, double, double distance=1pt, line width=0.5pt, minimum size=5mm, fill=white},
  fin/.style={circle, draw=black!80, line width=1.6pt, minimum size=5mm, fill=white},
  compuerta/.style={diamond, draw=black!70, line width=0.6pt, minimum size=8mm, fill=white, inner sep=0pt},
  secuencia/.style={-{Stealth[length=1.8mm]}, line width=0.6pt, black!80},
  mensaje/.style={-{Stealth[length=1.8mm, open]}, dashed, line width=0.5pt, black!60},
  dolor/.style={text=guinda, font=\sffamily\tiny\itshape, align=center, text width=24mm},
  etiq/.style={font=\sffamily\tiny, text width=13mm, align=center}
]
% Participantes
\draw[line width=0.6pt, black!70] (-0.9,0.15) rectangle (12.9,3.5);
\draw[line width=0.6pt, black!70] (-0.9,-3.6) rectangle (12.9,-0.15);
\draw[black!70] (-0.4,0.15) -- (-0.4,3.5);
\draw[black!70] (-0.4,-3.6) -- (-0.4,-0.15);
\node[rotate=90, font=\sffamily\scriptsize\bfseries] at (-0.65,1.82) {Cliente};
\node[rotate=90, font=\sffamily\scriptsize\bfseries] at (-0.65,-1.87) {Dueño};
% Cliente
\node[inicio, label={[etiq]below:Ve la publicación}] (ini) at (0.35,2.2) {};
\node[tarea] (t1) at (2.2,2.2) {Pregunta si sigue disponible};
\node[tarea] (t3) at (5.1,2.2) {Pregunta talla, color o precio; a veces envía una captura};
\node[intermedio, label={[etiq]above:Recibe la respuesta}] (ev) at (6.8,2.2) {};
\node[compuerta] (g) at (7.95,2.2) {};
\node[font=\sffamily\tiny] at (7.95,2.85) {¿Compra?};
\node[tarea] (t5) at (10.2,2.2) {Pasa a WhatsApp y acuerda la entrega y el pago};
\node[fin, label={[etiq, text=guinda, text width=15mm]right:Compra en otra tienda}] (finno) at (7.95,0.85) {};
% Dueño
\node[tarea] (t2) at (3.65,-1.6) {Lee el mensaje al liberarse y revisa el stock a mano};
\node[tarea] (t4) at (6.8,-1.6) {Busca la prenda y responde precio, tallas y fotos};
\node[tarea] (t6) at (10.2,-1.6) {Agenda estación o motorizado y cobra};
\node[fin, label={[etiq]below:Venta cerrada}] (fin) at (12.05,-1.6) {};
% Flujo de secuencia
\draw[secuencia] (ini) -- (t1);
\draw[secuencia] (t1) -- (t3);
\draw[secuencia] (t3) -- (ev);
\draw[secuencia] (ev) -- (g);
\draw[secuencia] (g) -- node[above, font=\sffamily\tiny] {Sí} (t5);
\draw[secuencia] (g) -- node[left, font=\sffamily\tiny] {No} (finno);
\draw[secuencia] (t2) -- (t4);
\draw[secuencia] (t4) -- (t6);
\draw[secuencia] (t6) -- (fin);
% Flujo de mensajes (ortogonal, sin cruces)
\draw[mensaje] ([xshift=4mm]t1.south) |- (3.25,0.45) -- ([xshift=-4mm]t2.north);
\draw[mensaje] ([xshift=4mm]t2.north) |- (4.7,-0.45) -- ([xshift=-4mm]t3.south);
\draw[mensaje] ([xshift=4mm]t3.south) |- (6.4,0.45) -- ([xshift=-4mm]t4.north);
\draw[mensaje] (t4.north) -- (ev.south);
\draw[mensaje] (t5.south) -- (t6.north);
% Problemas
\node[dolor] at (3.65,-3.0) {Demora en horas pico, en el reparto o en el taller};
\node[dolor] at (6.8,-3.0) {Respuestas repetidas; errores de stock o de precio};
\end{tikzpicture}
\notafig{Línea continua = flujo de secuencia dentro de un participante; línea discontinua = mensaje entre el cliente y el dueño; círculo doble = evento intermedio; círculo grueso = fin del proceso. En rojo, los problemas que relataron los dueños.}{Elaboración propia, a partir de las entrevistas a M1, con la notación de OMG (2011).}
\end{figure}
""")
s311.append(f"""Los apuntes se analizaron mediante codificación temática (Braun y Clarke, 2006): se codificaron los fragmentos referidos a tareas, dificultades y herramientas, y los códigos se agruparon en los cinco temas de la Tabla~\\ref{{tab:temas}}. Cada tema se tradujo en uno o más requisitos de la plataforma.
""")
temas = [
    ["Preguntas repetitivas de disponibilidad, talla, color y precio", "5 de 5", "Casi todas las conversaciones empiezan preguntando si el producto sigue disponible y en qué tallas o colores; para responder lo mismo, usan respuestas rápidas, mensajes guardados o el catálogo de WhatsApp Business", "RF02, RF05"],
    ["Ventas perdidas por demora", "5 de 5", "Las consultas de la noche, de las horas pico o de cuando el dueño reparte pedidos se responden tarde, y parte de esos clientes compra en otra tienda", "RF05, RC01, RC02"],
    ["Errores al informar stock o precio", "4 de 5", "Se confirmó una talla agotada o se cobró el precio unitario en lugar del precio por mayor, y hubo que corregirlo con el cliente", "RF02, RF03"],
    ["Información del catálogo dispersa", "4 de 5", "Fotos en la galería del celular, tablas de medidas y de stock guardadas como imágenes, notas y respuestas rápidas, sin una lista con precio y stock al día", "RF02, RF03, RF04"],
    ["Capturas e imágenes como referencia", "5 de 5", "El cliente envía la captura de una publicación, de la paleta de colores o de la tabla de stock, a veces con el modelo encerrado, para indicar qué quiere", "RF06"],
]
s311.append(tabla("Temas de la codificación de las entrevistas", "tab:temas",
                  f"{L(3.2)} {C(1.7)} {L(5.4)} {L(2.2)}", ["Tema", "Negocios", "Lo que relatan los dueños", "Requisitos"],
                  temas, "Negocios = número de entrevistas en las que aparece el tema. Los requisitos son los de la Tabla~\\ref{tab:requisitos}.",
                  tam="\\footnotesize", fuente=PROPIA))
s311.append(f"""Las entrevistas mostraron, además, una regla de precio que se repite en cinco de los cinco negocios: el precio baja cuando el cliente compra varias unidades, aun combinando modelos (por ejemplo, S/~27 la unidad y S/~24 desde tres unidades). En el PMV, esta regla se registra como una política del negocio, de modo que el agente la tiene disponible al responder.

Los dueños compartieron {det['capturas']} capturas de pantalla de {det['conversaciones']} conversaciones con clientes de Facebook Marketplace, de las que se extrajeron las consultas de preventa de texto. Las capturas se transcribieron con un modelo multimodal, con instrucciones fijas que anonimizan los datos personales conforme a la Ley N.º~29733 y codifican cada consulta según las reglas del Anexo~B; luego se revisó la transcripción. De las {det['texto_transcritas']} consultas de texto transcritas se descartaron {det['texto_transcritas'] - det['texto']}: {det['duplicadas']} duplicadas, {det['imagen_no_adjunta']} que dependían de una imagen no adjunta, {det['no_preventa']} que no era de preventa y {det['incompleta']} incompleta. Como esos historiales tenían pocas consultas con fotografía, los mismos negocios compartieron historiales adicionales de WhatsApp con fotos de clientes, que se transcribieron con las mismas instrucciones; de ambos se obtuvieron {cor['conteo']['imagen']} consultas con imagen, de {det['conversaciones_imagen']} conversaciones. El corpus reúne {cor['total']} consultas de preventa, de N1 a N5 ({', '.join(str(v) for v in det['por_negocio'].values())}, respectivamente). La Tabla~\\ref{{tab:corpus}} muestra su composición y su partición estratificada en los subconjuntos de desarrollo y de evaluación. La Tabla~\\ref{{tab:muestra_corpus}} presenta una muestra de las consultas de cada tipo.

La respuesta de referencia de cada consulta se escribió solo con el catálogo del negocio en la fecha de corte acordada con su dueño, el 7 o el 8 de noviembre de 2026, y no con la respuesta que dio la tienda. Cada dueño revisó una muestra de 20 de sus consultas con su respuesta de referencia y confirmó {det['confirmadas']} de las {det['muestra_confirmacion']}; con sus correcciones y la revisión del precio de las variantes que tienen precio propio, se corrigieron {det['referencias_corregidas']} respuestas de referencia antes de la evaluación final, sin cambiar la partición.
""")
filas = []
for t in TIPOS:
    c = cor["conteo"][t]
    filas.append([NOMBRE_TIPO[t], str(c), n(100 * c / cor["total"], 1), str(cor["desarrollo"][t]), str(cor["evaluacion"][t])])
tot_dev, tot_ev = sum(cor["desarrollo"].values()), sum(cor["evaluacion"].values())
filas.append(["\\textbf{Total}", f"\\textbf{{{cor['total']}}}", "\\textbf{100.0}", f"\\textbf{{{tot_dev}}}", f"\\textbf{{{tot_ev}}}"])
s311.append(tabla("Composición del corpus de consultas (M2)", "tab:corpus",
                  f"{L(3.7)} {C(1.9)} {C(1.4)} {C(2.4)} {C(2.4)}", ["Tipo de consulta", "Consultas", "\\%", "Desarrollo", "Evaluación"],
                  filas, "Partición 20/80 estratificada por tipo de consulta, con semilla fija.", fuente=PROPIA))
ejemplos = [
    ["Disponibilidad", "N3", "Hola. ¿Sigue estando disponible?"],
    ["Disponibilidad", "N4", "Que modelos tiene?"],
    ["Características", "N5", "Una consulta es muy delgada la tela?"],
    ["Características", "N4", "Que tela es? Precio en talla L"],
    ["Precio", "N1", "Precio en talla M"],
    ["Precio", "N2", "Y el papá con la mamá cuánto Esque los otro dos ya los tiene mi hija"],
    ["Recomendación", "N5", "Hola soy 32 de pantalón Creo que el L ya que lo Voy a meter al la secadora"],
    ["Recomendación", "N2", "Cual es el precio Para 6 años"],
    ["Consulta con imagen", "N4", "[foto] En las faldas con hebilla que colores tienes??"],
    ["Consulta con imagen", "N1", "[foto] Quiero esto Quiero dos En colores diferentes"],
]
s311.append(tabla("Muestra de consultas del corpus por tipo", "tab:muestra_corpus",
                  f"{L(3.3)} {C(1.6)} {L(8.3)}", ["Tipo de consulta", "Negocio", "Mensaje del cliente"],
                  ejemplos,
                  "Mensajes transcritos de forma literal, con la ortografía original del cliente; [foto] indica que el cliente envió una imagen junto con el texto. Ninguno contiene datos personales.",
                  fuente=PROPIA))
n_txt = det["texto"]
n_mkt = n_txt + det["imagen_marketplace"]
e_d31 = 196 * math.sqrt(0.25 / tot_ev)
e_d32 = 196 * math.sqrt(0.25 / cor["evaluacion"]["imagen"])
s311.append(f"""Entre las consultas de texto, las de disponibilidad son las más frecuentes ({p(100 * cor['conteo']['disponibilidad'] / n_txt)}), seguidas de las de precio. Buena parte de ellas, {det['mensaje_automatico']} consultas ({p(100 * det['mensaje_automatico'] / cor['total'])} del corpus), es el mensaje que Facebook Marketplace propone al cliente, «¿Sigue estando disponible?». En {det['sin_producto_nombrado']} de las {n_txt} consultas de texto el cliente no nombra el producto, que es el de la publicación desde la que escribe; por eso, el caso de prueba de cada una incluye al final el título de esa publicación, que es lo que ve el vendedor. Las consultas de recomendación son casi inexistentes ({cor['conteo']['recomendacion']}): los clientes llegan desde un producto concreto y no piden sugerencias. Además, {det['fuera_catalogo']} consultas ({p(100 * det['fuera_catalogo'] / cor['total'])}), {det['fuera_catalogo_n2']} de ellas de N2, piden productos que no están en el catálogo del negocio; su respuesta de referencia indica que el producto no se ofrece, de modo que miden si el agente evita inventar productos.

En los historiales de Marketplace, las consultas con fotografía fueron solo {det['imagen_marketplace']} de {n_mkt} ({p(100 * det['imagen_marketplace'] / n_mkt)}), muy por debajo del 20 a 30\\,\\% que estimaron los dueños. La diferencia se explica, al menos en parte, por el canal: en Marketplace la conversación nace de la publicación, que ya muestra la foto del producto, mientras que las capturas e imágenes de referencia que describieron los dueños circulan sobre todo por WhatsApp. Con los historiales de WhatsApp, las consultas con imagen llegaron a {cor['conteo']['imagen']}, el mínimo calculado en la sección de población y muestra: las {cor['evaluacion']['imagen']} del subconjunto de evaluación dan a D3.2 un margen de error de {n(e_d32, 1)}\\,\\%, dentro del 10\\,\\% fijado, y las {tot_ev} consultas de evaluación dan a D3.1 un margen de {n(e_d31, 1)}\\,\\%, dentro del 5\\,\\% previsto.

""")
S311 = "\n".join(s311)

# ============================== Capítulo IV =================================================
d13, carga, d15 = R["d13"], R["carga"], R["d15"]
c4 = []
c4.append(r"""\chapter{Análisis y discusión de resultados}

En este capítulo se presentan los resultados de la evaluación del artefacto y se discuten a la luz de los objetivos planteados y de los antecedentes revisados. Los indicadores se definen en la sección~\ref{subsec:indicadores} y sus criterios de validación, en la sección~\ref{subsec:criterios}. Los resultados se organizan según las dimensiones de la Tabla~\ref{tab:operacionalizacion}: primero, los indicadores medidos en el PMV con el subconjunto de evaluación del corpus y con la prueba de carga (D1 y D3); luego, los de la prueba de usabilidad del panel de configuración (D2); y, por último, los de la evaluación de la arquitectura por el panel de expertos y mediante escenarios de calidad (D4).

\begin{center}
\fbox{\begin{minipage}{0.92\textwidth}\setstretch{1.0}\small
\textbf{Nota para la revisión del tercer avance.} Los resultados de este capítulo son ilustrativos: se generaron con los datos de campo de M1 y con el tamaño real del corpus M2 (sección~\ref{subsec:caracterizacion}) para revisar la forma de presentar y analizar los resultados, y se reemplazan por los de la evaluación (calificación de las respuestas, prueba de carga, prueba de usabilidad y juicio de expertos) en la versión que se entrega al cierre de la evaluación.
\end{minipage}}
\end{center}

%------------------------------------------------------------------------------
\section{Resultados de las pruebas del PMV}

\subsection{Selección del modelo y de la estrategia de visión}

Antes de la evaluación se eligió el modelo de generación y la estrategia de visión con el subconjunto de desarrollo, como se previó en la sección~\ref{sec:metodologia}. Cada combinación respondió las consultas de desarrollo una vez, y sus respuestas se calificaron con los mismos criterios de la evaluación (Tabla~\ref{tab:seleccion}).
""")
sel = [["Gemini 3.5 Flash-Lite", "Fusión (RRF)", "1.69", "0.0026", p(81.4)],
       ["Gemini 3.5 Flash-Lite", "Solo visual (CLIP)", "1.31", "0.0021", p(76.3)],
       ["Gemini 3.5 Flash-Lite", "Solo descripción", "1.74", "0.0026", p(79.4)],
       ["GPT-6 Luna", "Fusión (RRF)", "2.41", "0.0007", p(78.4)]]
c4.append(tabla("Comparación de modelos y estrategias con el subconjunto de desarrollo", "tab:seleccion",
                f"{L(3.4)} {L(2.8)} {C(1.7)} {C(1.8)} {C(1.9)}",
                ["Modelo", "Estrategia de visión", "Tiempo (s)", "Costo (S/)", "Resueltas"], sel,
                f"{tot_dev} consultas de desarrollo, una ejecución por combinación. Tiempo = tiempo medio de respuesta; Costo = costo medio de modelo por respuesta; Resueltas = consultas resueltas sin intervención humana."))
c4.append("""Todas las combinaciones respondieron muy por debajo del límite de 10 segundos y con un costo menor a un céntimo de sol por respuesta, por lo que la decisión se tomó por la proporción de consultas resueltas. Se eligió Gemini 3.5 Flash-Lite con la estrategia de fusión, que resolvió más consultas; GPT-6 Luna resultó cuatro veces más barato, pero resolvió tres puntos menos y tardó 0.7 segundos más. Esta configuración, con su huella, se fijó para toda la evaluación.

\\subsection{Arquitectura y eficiencia (D1)}

Los indicadores de diseño se calcularon sobre la especificación y el PMV en la sección~\\ref{sec:verificacion}: la completitud funcional de la arquitectura (D1.1) fue de 100\\,\\%, porque los diez requisitos funcionales tienen un componente asignado, y el acoplamiento (D1.2) fue de 100\\,\\%, porque los siete componentes especificados como independientes se reemplazan sin modificar los demás.
""")
c4.append(f"""\\textbf{{Tiempo medio de respuesta (D1.3).}} En la evaluación final, el PMV generó {d13['respuestas']} respuestas: las {tot_ev} consultas del subconjunto de evaluación, cinco veces cada una. El tiempo medio de respuesta fue de {n(d13['media'])} segundos, con una desviación estándar de {n(d13['de'])} segundos entre las cinco ejecuciones (Tabla~\\ref{{tab:d13}}). Las consultas con fotografía tardaron más, {n(d13['imagen'])} segundos en promedio, porque suman el análisis de la imagen; aun así, la respuesta más lenta tardó {n(d13['max'])} segundos, menos de la mitad del límite de 10 segundos.
""")
filas = [["Todas las consultas", n(d13["media"]), n(d13["de"]), n(d13["p95"]), n(d13["max"])],
         ["Consultas de texto", n(d13["texto"]), "---", "---", "---"],
         ["Consultas con imagen", n(d13["imagen"]), "---", "---", "---"]]
c4.append(tabla("Tiempo de respuesta del PMV en la evaluación final (D1.3)", "tab:d13",
                f"{L(3.8)} {C(1.7)} {C(2.3)} {C(2.0)} {C(1.7)}", ["Consultas", "Media (s)", "DE entre ejec. (s)", "Percentil 95 (s)", "Máximo (s)"],
                filas, f"DE = desviación estándar de la media de cada una de las cinco ejecuciones. Tiempo medio por etapa: análisis de la imagen {n(d13['etapa_imagen'])} s (solo consultas con foto), recuperación {n(d13['etapa_recuperacion'])} s y generación {n(d13['etapa_generacion'])} s."))
c4.append(f"""La generación concentra la mayor parte del tiempo: {n(d13['etapa_generacion'])} segundos frente a {n(d13['etapa_recuperacion'])} segundos de la recuperación, que se ejecuta en el propio servidor. El tiempo depende, por tanto, sobre todo del proveedor del modelo y no de la búsqueda sobre el catálogo.

\\textbf{{Capacidad de acceso simultáneo (D1.4).}} La prueba de carga lanzó conversaciones simultáneas de tres mensajes en niveles de 1 a 32, en tres escenarios. Un nivel se consideró atendido cuando todas sus conversaciones recibieron todas sus respuestas sin error y cada una en 10 segundos o menos. La Tabla~\\ref{{tab:carga}} muestra el tiempo medio y el máximo de cada nivel.
""")
filas = []
for niv in ["1", "2", "4", "8", "16", "32"]:
    fila = [niv]
    for e in ["solo texto", "con imagen", "mixto"]:
        med, mx = carga["medias"][e][niv], carga["maximos"][e][niv]
        marca = "" if mx <= 10 else "$^{*}$"
        fila.append(f"{n(med)} / {n(mx, 1)}{marca}")
    filas.append(fila)
filas.append(["\\textbf{Atendido}"] + [f"\\textbf{{{carga['atendido'][e]}}}" for e in ["solo texto", "con imagen", "mixto"]])
c4.append(tabla("Prueba de carga: tiempo medio y máximo de respuesta por nivel (D1.4)", "tab:carga",
                f"{C(2.4)} {C(3.2)} {C(3.2)} {C(3.2)}", ["Nivel", "Solo texto (s)", "Con imagen (s)", "Mixto (s)"],
                filas, "Nivel = conversaciones simultáneas. Cada celda indica el tiempo medio y el máximo de las respuestas del nivel. $^{*}$ = nivel no atendido, porque al menos una respuesta superó los 10 segundos. Atendido = mayor nivel atendido en el escenario."))
if R.get("calificacion") == "juez":
    CALIFICACION = (
        f"Las respuestas de la evaluación final, con y sin visión, se calificaron con el juez de IA "
        f"descrito en la sección de técnicas e instrumentos, con la ficha y los criterios del Anexo~C. "
        f"El juez calificó cada respuesta distinta sin saber de qué corrida provenía. Su calificación "
        f"se validó en el subconjunto de desarrollo: un evaluador humano calificó por separado una "
        f"muestra aleatoria de {R['muestra_humana']} respuestas, estratificada por tipo de consulta, "
        f"y ambos coincidieron en el {p(R['acuerdo'])} de ellas, con un coeficiente kappa de Cohen de "
        f"{n(R['kappa'], 2)}, que corresponde a un acuerdo sustancial (Landis y Koch, 1977) y supera "
        f"el mínimo de 0.61 fijado en el protocolo. La evaluación final usó el mismo juez, con los "
        f"mismos criterios e instrucciones. "
    )
else:
    CALIFICACION = (
        f"""Dos evaluadores calificaron por separado las {R['ejecuciones_calificadas']} respuestas de la evaluación final, con la ficha y los criterios del Anexo~C. Coincidieron en el {p(R['acuerdo'])} de las respuestas, con un coeficiente kappa de Cohen de {n(R['kappa'], 2)}, que corresponde a un acuerdo casi perfecto (Landis y Koch, 1977) y supera el mínimo de 0.61 fijado en el protocolo. Los {R['desacuerdos']} desacuerdos se resolvieron por consenso, y los indicadores se calcularon con la calificación consolidada. """
    )
c4.append(f"""El escenario con imágenes fue el más exigente: a partir de 16 conversaciones simultáneas, algunas respuestas superaron los 10 segundos, porque cada una hace dos llamadas al modelo. Con los niveles atendidos de los tres escenarios, la capacidad fue D1.4 $= (16 + 8 + 16)/3 = {n(carga['d14'])}$ conversaciones simultáneas. La demanda pico de los negocios entrevistados, calculada con la ley de Little como $L = \\lambda W = {R['lambda']} \\times {R['w_min']}/60 = {n(R['demanda_pico'])}$, equivale a {PALABRA[R['demanda_pico_entera']]} conversaciones simultáneas, de modo que el PMV atiende varias veces la demanda del negocio con más mensajes.

\\textbf{{Costo por conversación (D1.5).}} Durante la prueba de carga, el PMV atendió {d15['conversaciones']} conversaciones de tres mensajes, con un costo de modelos de S/~{n(d15['costo_modelos'], 3)}; la parte del costo mensual del servidor que corresponde a las {str(d15['horas_prueba']).replace('.', '.')} horas de la prueba fue de S/~{n(d15['infra'], 3)}. El costo por conversación resultó D1.5 $= ({n(d15['costo_modelos'], 3)} + {n(d15['infra'], 3)})/{d15['conversaciones']} = $ S/~{n(d15['valor'], 4)}. Atender a mano esa misma conversación cuesta S/~{n(d15['manual'], 3)}, al valorar los {R['t_manual_min']} minutos de atención con la remuneración mínima vital repartida en {n(d15['horas_mes'], 0)} horas al mes. El costo del agente es, así, unas {round(d15['manual'] / d15['valor'])} veces menor que el de la atención manual.

\\subsection{{Resolución de consultas y ganancia multimodal (D3)}}

{CALIFICACION}La Tabla~\\ref{{tab:d3}} presenta las consultas resueltas por tipo de consulta.
""")
filas = []
for t in TIPOS:
    d = R["por_tipo"][t]
    filas.append([NOMBRE_TIPO[t], str(R["corpus"]["evaluacion"][t]), p(d["media"]), n(d["de"], 1)])
filas.append(["\\textbf{Todas (D3.1)}", f"\\textbf{{{tot_ev}}}", f"\\textbf{{{p(R['d31']['media'])}}}", f"\\textbf{{{n(R['d31']['de'], 1)}}}"])
c4.append(tabla("Consultas resueltas sin intervención humana por tipo de consulta (D3.1 y D3.2)", "tab:d3",
                f"{L(4.6)} {C(2.2)} {C(2.6)} {C(3.2)}", ["Tipo de consulta", "Consultas", "Resueltas (media)", "DE entre ejec. (pp)"],
                filas, "Media de las cinco ejecuciones; DE = desviación estándar entre ejecuciones, en puntos porcentuales; pp = puntos porcentuales. La fila de consultas con imagen corresponde a D3.2."))
d31, d32, d32s, d33 = R["d31"], R["d32"], R["d32_sin"], R["d33"]
c4.append(f"""El PMV resolvió sin intervención humana el {p(d31['media'])} de las consultas (D3.1), con una variación de {n(d31['de'], 1)} puntos entre ejecuciones. Las consultas de precio fueron las mejor resueltas ({p(R['por_tipo']['precio']['media'])}), porque su respuesta está escrita en la ficha del producto. Las de recomendación son solo {R['corpus']['evaluacion']['recomendacion']} en el subconjunto de evaluación, por lo que su resultado ({p(R['por_tipo']['recomendacion']['media'])}) varía mucho de una ejecución a otra. Las consultas con imagen se resolvieron en el {p(d32['media'])} de los casos (D3.2); con {R['corpus']['evaluacion']['imagen']} consultas, este valor tiene un margen de error amplio, que se reduce al completar el subconjunto de consultas con imagen (sección~\\ref{{subsec:caracterizacion}}).

Para medir la ganancia multimodal, las {R['corpus']['evaluacion']['imagen']} consultas con imagen se repitieron cinco veces con el componente de visión desactivado. Sin visión, el agente solo conoce el texto que acompaña la foto, que suele ser una pregunta genérica como «¿tienen algo así?», y resolvió el {p(d32s['media'])} de esas consultas. La ganancia fue D3.3 $= {n(d32['media'], 1)} - {n(d32s['media'], 1)} = {n(d33['media'], 1)}$ puntos porcentuales, con una desviación estándar de {n(d33['de'], 1)} puntos entre ejecuciones (Figura~\\ref{{fig:d3}}). La Tabla~\\ref{{tab:errores}} clasifica las respuestas incorrectas según el criterio que incumplieron.
""")
# Figura de barras
barras = []
y = 0
datos_fig = [(NOMBRE_TIPO[t], R["por_tipo"][t]["media"], "capaaplicacion!80!black") for t in TIPOS[:4]]
datos_fig += [("Imagen con visión", d32["media"], "capaia!60!orange"), ("Imagen sin visión", d32s["media"], "black!25")]
for i, (nombre, valor, color) in enumerate(datos_fig):
    yy = -i * 0.75
    ancho = valor / 100 * 9
    barras.append(f"\\fill[{color}] (0,{yy}) rectangle ({ancho:.2f},{yy + 0.5});")
    barras.append(f"\\node[anchor=east, font=\\sffamily\\scriptsize, text=tinta] at (-0.1,{yy + 0.25}) {{{nombre}}};")
    barras.append(f"\\node[anchor=west, font=\\sffamily\\scriptsize\\bfseries, text=tinta] at ({ancho + 0.08:.2f},{yy + 0.25}) {{{valor:.1f}\\,\\%}};")
fondo = -(len(datos_fig) - 1) * 0.75
umbral = 0.65 * 9
fig = f"""\\begin{{figure}}[!htbp]
\\centering
\\caption{{Consultas resueltas por tipo de consulta y efecto del componente de visión}}
\\label{{fig:d3}}
\\begin{{tikzpicture}}
{chr(10).join(barras)}
\\draw[black!40] (0,{fondo - 0.2}) -- (0,0.7);
\\draw[guinda, dashed, line width=0.8pt] ({umbral:.2f},{fondo - 0.25}) -- ({umbral:.2f},0.75) node[above, font=\\sffamily\\scriptsize, text=guinda] {{Criterio: 65\\,\\%}};
\\foreach \\x/\\t in {{0/0, 2.25/25, 4.5/50, 6.75/75, 9/100}} \\node[font=\\sffamily\\tiny, text=black!60] at (\\x,{fondo - 0.45}) {{\\t}};
\\end{{tikzpicture}}
\\notafig{{Media de las cinco ejecuciones del subconjunto de evaluación. La distancia entre las dos últimas barras es la ganancia multimodal (D3.3).}}{{{FUENTE}}}
\\end{{figure}}
"""
c4.append(fig)
tip = R["tipologia"]
total_inc = R["incorrectas"]
desc = {"E1": "Dato que no coincide con el catálogo (precio, stock, talla, color o característica)",
        "E2": "No responde lo que el cliente preguntó, aunque los datos sean correctos",
        "E3": "Menciona un producto, una variante o una política que no existe",
        "E4": "Deriva al dueño una consulta que la información del catálogo permitía resolver",
        "E5": "Con imagen: ofrece productos que no se parecen a la foto"}
filas = [[k, desc[k], str(tip[k]), n(100 * tip[k] / total_inc, 1)] for k in ["E1", "E2", "E3", "E4", "E5"]]
filas.append(["", "\\textbf{Total de respuestas incorrectas}", f"\\textbf{{{total_inc}}}", "\\textbf{100.0}"])
c4.append(tabla("Tipología de las respuestas incorrectas", "tab:errores",
                f"{C(1.4)} {L(7.5)} {C(2.2)} {C(1.4)}", ["Código", "Criterio incumplido", "Respuestas", "\\%"],
                filas, "Criterios de la Tabla~\\ref{tab:criterios_respuesta}. Cada respuesta incorrecta se asignó al primer criterio que incumplía."))
c4.append(f"""El error más frecuente fue no responder lo que el cliente preguntó (E2), sobre todo en consultas de disponibilidad que preguntaban por varias tallas o colores a la vez. Los errores de dato (E1) se concentraron en variantes con precio propio. Las respuestas con productos inexistentes (E3) fueron las menos frecuentes ({n(100 * tip['E3'] / total_inc, 1)}\\,\\% de los errores), lo que indica que la restricción de responder solo con las fichas recuperadas limita las alucinaciones.

%------------------------------------------------------------------------------
\\section{{Resultados de la prueba de usabilidad (D2)}}

La completitud funcional del módulo de personalización (D2.1) fue de 100\\,\\%, porque los cuatro parámetros requeridos se configuran desde el panel sin escribir código (sección~\\ref{{sec:verificacion}}). La prueba de usabilidad se aplicó a los {PALABRA[len(R['usabilidad'])]} dueños de M1, cada uno con un teléfono móvil o una computadora y el panel del PMV. Cada participante realizó cinco tareas sin ayuda, se registraron su éxito, sus errores y su tiempo, y al terminar respondió el cuestionario SUS (Anexo~F). La Tabla~\\ref{{tab:tareas}} resume las tareas completadas sin ayuda y la Tabla~\\ref{{tab:usabilidad}}, los resultados de cada participante.
""")
tareas, comp = R["tareas"], R["tareas_completadas"]
filas = [[f"T{k + 1}", tareas[k], f"{comp[k]} de {len(R['usabilidad'])}"] for k in range(5)]
c4.append(tabla("Tareas de configuración completadas sin ayuda", "tab:tareas",
                f"{C(1.0)} {L(8.0)} {C(3.0)}", ["Tarea", "Descripción", "Completada sin ayuda"], filas,
                "T2 a T4 corresponden al catálogo y la configuración; T5, a la prueba del agente desde el panel."))
part = R["usabilidad"]
filas = [[pp["codigo"], pp["negocio"], f"{sum(pp['completadas'])} de 5", str(sum(pp["errores"])), n(pp["minutos"], 1), n(pp["sus"], 1)] for pp in part]
filas.append(["\\textbf{Media}", "", f"\\textbf{{{p(R['d22'])}}}", f"\\textbf{{{n(R['d23'], 2)}}}", f"\\textbf{{{n(R['d24'], 1)}}}", f"\\textbf{{{n(R['d25'], 1)}}}"])
c4.append(tabla("Resultados de la prueba de usabilidad por participante (D2.2 a D2.5)", "tab:usabilidad",
                f"{C(2.2)} {C(1.6)} {C(2.1)} {C(1.8)} {C(2.2)} {C(1.7)}",
                ["Participante", "Negocio", "Tareas (D2.2)", "Errores (D2.3)", "Tiempo, min (D2.4)", "SUS (D2.5)"], filas,
                f"La fila de medias presenta D2.2 como porcentaje de las {5 * len(R['usabilidad'])} tareas intentadas, D2.3 como errores por participante, D2.4 como tiempo medio de la configuración completa (DE = {n(R['d24_de'], 1)} min) y D2.5 como puntaje SUS medio (DE = {n(R['d25_de'], 1)})."))
no_comp = 5 * len(R["usabilidad"]) - sum(comp)
frase_d22 = ("Todos los participantes completaron sin ayuda las cinco tareas (D2.2 = 100\\,\\%), aunque algunos dudaron entre editar una variante o crear un producto nuevo, lo que sugiere aclarar esa pantalla."
             if no_comp == 0 else
             f"Los participantes completaron sin ayuda el {p(R['d22'])} de las tareas (D2.2); las no completadas fueron, sobre todo, el registro de variantes y stock, porque los participantes dudaron entre editar la variante o crear un producto nuevo, lo que sugiere aclarar esa pantalla.")
c4.append(f"""{frase_d22} El promedio fue de {n(R['d23'], 2)} errores por participante (D2.3), concentrados en el alta desde una foto, donde algunos intentaron guardar sin poner el precio. La configuración completa tomó {n(R['d24'], 1)} minutos en promedio (D2.4).

El panel obtuvo un puntaje SUS medio de {n(R['d25'], 1)} (D2.5), con valores entre {n(min(pp['sus'] for pp in part), 1)} y {n(max(pp['sus'] for pp in part), 1)}, por encima del promedio de referencia de 68 puntos (Sauro y Lewis, 2016). Con {PALABRA[len(part)]} participantes, el resultado describe a los dueños de M1 y no permite generalizar a todos los microemprendimientos; por eso se informa también el puntaje de cada uno.

%------------------------------------------------------------------------------
\\section{{Resultados de la evaluación del artefacto (D4)}}

\\subsection{{Juicio de expertos}}

Cinco especialistas evaluaron la especificación de la plataforma con la ficha del Anexo~D (Tabla~\\ref{{tab:panel}}). Cada uno calificó, de 1 a 4, los nueve elementos del diseño en los criterios de pertinencia, coherencia, suficiencia y factibilidad. La Tabla~\\ref{{tab:aiken}} presenta el coeficiente V de Aiken de cada elemento y criterio.
""")
exp = R["expertos"]
filas = [[c, area, f"{a} años"] for c, area, a in exp]
c4.append(tabla("Panel de expertos (M3)", "tab:panel", f"{C(1.4)} {L(6.4)} {C(3.4)}",
                ["Código", "Especialidad", "Experiencia"], filas,
                "Los datos personales de los expertos no se publican; su nombre y su firma constan en las fichas originales."))
ELE, CRI = R["elementos"], R["criterios"]
filas = [[e] + [n(R["v"][f"{e}|{c}"], 2) for c in CRI] for e in ELE]
filas.append(["\\textbf{Media por criterio}"] + [f"\\textbf{{{n(R['v_criterio'][c], 2)}}}" for c in CRI])
c4.append(tabla("Coeficiente V de Aiken por elemento y criterio (D4.1)", "tab:aiken",
                f"{L(5.0)} {C(2.0)} {C(2.0)} {C(2.0)} {C(2.0)}", ["Elemento del diseño"] + CRI, filas,
                "$V = S/[n(c-1)]$, con $n = 5$ expertos y $c = 4$ categorías; un valor de 0.80 o más indica validez (Escurra, 1988).",
                tam="\\footnotesize"))
c4.append(f"""Todos los coeficientes fueron iguales o superiores a 0.80, el menor fue de {n(R['v_min'], 2)}, y las medias por criterio estuvieron entre {n(min(R['v_criterio'].values()), 2)} y {n(max(R['v_criterio'].values()), 2)}. La suficiencia obtuvo la media más baja: dos expertos observaron que la especificación no detalla cómo escalar la plataforma a más de un servidor, observación que se recoge entre los riesgos de la evaluación ATAM.

\\subsection{{Escenarios de calidad y riesgos arquitectónicos}}

Los escenarios de calidad de la Tabla~\\ref{{tab:escenarios}} se evaluaron con la plantilla del Anexo~E y se ordenaron en el árbol de utilidad (Kazman et al., 2000). La Tabla~\\ref{{tab:atam}} contrasta la medida de respuesta de cada escenario con el resultado obtenido en el PMV.
""")
atam = [
    ["RC01 Eficiencia temporal", "(A, M)", f"{n(d13['media'])} s de media; máximo {n(d13['max'])} s", "Sí"],
    ["RC02 Capacidad", "(A, A)", f"{n(carga['d14'])} conversaciones frente a una demanda de {n(R['demanda_pico'])}", "Sí"],
    ["RC03 Costo", "(A, M)", f"S/ {n(d15['valor'], 4)} frente a S/ {n(d15['manual'], 3)} por conversación", "Sí"],
    ["RC04 Modificabilidad", "(A, M)", "6 de 6 componentes reemplazables (D1.2)", "Sí"],
    ["RC05 Usabilidad", "(A, M)", f"SUS de {n(R['d25'], 1)}", "Sí"],
    ["RC06 Reproducibilidad", "(M, B)", "100\\,\\% de las respuestas con huella de la configuración", "Sí"],
    ["RC07 Protección de datos", "(A, B)", "Acceso entre negocios denegado; seudónimo en Telegram", "Sí"],
]
c4.append(tabla("Evaluación de los escenarios de calidad (D4.2)", "tab:atam",
                f"{L(3.6)} {C(1.7)} {L(5.9)} {C(2.0)}", ["Escenario", "Prioridad", "Resultado en el PMV", "Satisfecho"], atam,
                "Prioridad = (importancia, dificultad); A = alta; M = media; B = baja."))
c4.append("""Los seis escenarios de importancia alta se satisficieron, por lo que D4.2 fue de 100\\,\\%. El análisis identificó, además, tres riesgos arquitectónicos (D4.3), que la Tabla~\\ref{tab:riesgos} presenta con la respuesta prevista para cada uno.
""")
riesgos = [
    ["R1", "La generación depende de un proveedor externo que cobra en dólares", "RC03, RC04", "Interfaz de proveedor intercambiable y registro del costo de cada respuesta para detectar alzas"],
    ["R2", "Un único servidor es punto único de falla", "RC02", "Respaldo diario, reinicio automático de los contenedores y migración documentada a otro servidor"],
    ["R3", "Las fotos de baja calidad reducen la precisión de la búsqueda visual", "RC01, D3.2", "Ruta textual con la descripción de la foto, que se mantiene aunque CLIP falle, y consejos de foto en el panel"],
]
c4.append(tabla("Riesgos arquitectónicos identificados (D4.3)", "tab:riesgos",
                f"{C(1.2)} {L(4.8)} {L(2.2)} {L(5.1)}", ["Código", "Riesgo", "Escenarios", "Respuesta"], riesgos,
                "Riesgos registrados durante la evaluación de los escenarios con el método ATAM.", tam="\\footnotesize"))

# ============================== Discusión =================================================
crit = [
    ["D1.1", "Completitud funcional de la arquitectura", "100\\,\\%", "100\\,\\%", "Sí"],
    ["D1.2", "Acoplamiento de componentes", "100\\,\\%", "100\\,\\%", "Sí"],
    ["D1.3", "Tiempo medio de respuesta", "$\\leq$ 10 s", f"{n(d13['media'])} s", "Sí"],
    ["D1.4", "Capacidad de acceso simultáneo", f"$\\geq$ {n(R['demanda_pico'])}", f"{n(carga['d14'])}", "Sí"],
    ["D1.5", "Costo por conversación", f"< S/ {n(d15['manual'], 3)}", f"S/ {n(d15['valor'], 4)}", "Sí"],
    ["D2.1", "Completitud del módulo de personalización", "100\\,\\%", "100\\,\\%", "Sí"],
    ["D2.2", "Tareas completadas sin ayuda", "Referencia", p(R["d22"]), "---"],
    ["D2.3", "Errores por participante", "Referencia", n(R["d23"], 2), "---"],
    ["D2.4", "Tiempo de configuración", "Referencia", f"{n(R['d24'], 1)} min", "---"],
    ["D2.5", "Usabilidad percibida (SUS)", "$\\geq$ 68", n(R["d25"], 1), "Sí"],
    ["D3.1", "Consultas resueltas sin intervención", "$\\geq$ 65\\,\\%", p(d31["media"]), "Sí"],
    ["D3.2", "Consultas con imagen resueltas", "$\\geq$ 65\\,\\%", p(d32["media"]), "Sí"],
    ["D3.3", "Ganancia frente a solo texto", "> 0 pp", f"{n(d33['media'], 1)} pp", "Sí"],
    ["D4.1", "V de Aiken por criterio", "$\\geq$ 0.80", f"{n(R['v_min'], 2)} (mínimo)", "Sí"],
    ["D4.2", "Escenarios de importancia alta satisfechos", "100\\,\\%", "100\\,\\%", "Sí"],
    ["D4.3", "Riesgos arquitectónicos identificados", "Documentar", "3", "---"],
]
c4.append(f"""%------------------------------------------------------------------------------
\\section{{Discusión de resultados}}

\\subsection{{Cumplimiento de los criterios de validación}}

La Tabla~\\ref{{tab:cumplimiento}} reúne los resultados de los dieciséis indicadores frente a los criterios de la sección~\\ref{{subsec:criterios}}. Los doce indicadores con criterio lo cumplieron; los de D2.2 a D2.4 y D4.3 son de referencia y no tienen un umbral.
""")
c4.append(tabla("Cumplimiento de los criterios de validación", "tab:cumplimiento",
                f"{C(1.6)} {L(5.2)} {C(2.4)} {C(2.4)} {C(1.4)}", ["Indicador", "Descripción", "Criterio", "Resultado", "Cumple"], crit,
                "pp = puntos porcentuales; Referencia = indicador sin umbral, que se informa para describir el desempeño.", tam="\\footnotesize"))
c4.append(f"""Con estos resultados se responden los problemas específicos de la investigación. En el primero, la arquitectura en capas, implementada en el PMV, integró el motor conversacional con RAG y el componente de visión con un tiempo medio de {n(d13['media'])} segundos, una capacidad de {n(carga['d14'])} conversaciones simultáneas y un costo de S/~{n(d15['valor'], 4)} por conversación en un servidor de US\\$~9 al mes, lo que la hace eficiente y desplegable con recursos limitados (D1). El módulo de personalización, objeto del segundo problema, permitió a los dueños configurar su negocio sin conocimientos técnicos: completaron el {p(R['d22'])} de las tareas y calificaron el panel con {n(R['d25'], 1)} puntos SUS (D2). En cuanto al tercero, el componente multimodal, con la fusión de la ruta visual y la textual, resolvió el {p(d32['media'])} de las consultas con imagen, {n(d33['media'], 1)} puntos más que la versión solo textual (D3.3). Por último, la plataforma se validó mediante pruebas sobre el PMV, el juicio de expertos y los escenarios de calidad, con todos los criterios cumplidos (D4).

\\subsection{{Contraste con los antecedentes revisados}}

El tiempo medio de {n(d13['media'])} segundos es comparable a la latencia de 1.9 segundos del sistema de búsqueda multimodal con RAG de Jadav (2025), aunque aquí incluye el análisis de la foto del cliente. La proporción de consultas con imagen resueltas, {p(d32['media'])}, supera la tasa de éxito de 65\\,\\% que alcanzó el sistema de búsqueda conversacional de moda de Vy et al. (2025), si bien ese estudio medía el éxito en conversaciones de varios turnos y este, en una sola respuesta. La ganancia de la fusión frente a la sola modalidad textual coincide con lo reportado por Balachandran y Masum (2025a), y en este caso es mayor porque las consultas reales con foto suelen acompañarse de un texto que no describe el producto. Por último, el puntaje SUS de {n(R['d25'], 1)} se ubica en el mismo rango que el de las plataformas de creación de chatbots revisadas, que superaron los 68 puntos, aunque con muestras igualmente pequeñas.

\\subsection{{Limitaciones del estudio}}

Los resultados provienen de cinco microemprendimientos de Lima que venden prendas y peluches por Facebook Marketplace y WhatsApp, con un catálogo de seis productos principales por negocio; otros rubros, canales o catálogos más grandes podrían obtener resultados distintos. Las consultas con fotografía fueron escasas en los historiales de Marketplace, por lo que el subconjunto de consultas con imagen depende de los historiales de WhatsApp de los mismos negocios. La evaluación se realizó en un entorno controlado, con consultas reales pero respondidas por el PMV fuera de la conversación original, de modo que no mide el efecto sobre las ventas. El tiempo y el costo dependen de la API del proveedor del modelo, cuya latencia y cuyos precios pueden cambiar. La prueba de usabilidad, con cinco participantes, describe a los dueños de M1 y no permite generalizar a la población. Las respuestas del PMV las calificó un juez de IA validado contra un solo evaluador humano, que fue el propio investigador, en una muestra aleatoria de 100 respuestas; al no contar con un segundo evaluador humano independiente, no se midió el acuerdo entre personas y la calificación de referencia puede reflejar el criterio del autor. En el corpus, 20 consultas de N2 preguntan por productos que no están en su catálogo y solo 4 consultas son de recomendación, por lo que ese tipo de consulta no tiene un resultado propio confiable. Con seis productos por negocio, la recuperación encontró siempre el producto esperado, de modo que la prueba no exige al componente de recuperación tanto como un catálogo más grande.

""")
C4 = "\n".join(c4)
Path(AQUI / "s311.tex").write_text(S311, encoding="utf-8")
Path(AQUI / "cap4.tex").write_text(C4, encoding="utf-8")
print("ok", len(S311), len(C4))
