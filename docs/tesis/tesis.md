<!-- TESIS: archivo generado desde main.tex. Editar solo la prosa; no modificar los bloques ```latex ni las marcas {#...} y <!-- ... -->. -->

```latex
%==============================================================================
%  TESIS - UNIVERSIDAD NACIONAL DE INGENIERIA - FIIS
%  "Diseño de una Plataforma para la Creación de Agentes Conversacionales de
%   Ventas Personalizados con Capacidades Multimodales para
%   Microemprendimientos en Redes Sociales"
%
%  Autor: Miller Joaquin Obispo Velasquez
%
%  COMPILACION:
%    - Con pdfLaTeX: usa Helvetica (metricamente equivalente a Arial).
%    - Con XeLaTeX o LuaLaTeX: usa Arial real (recomendado si el jurado exige
%      literalmente la tipografia Arial). Requiere tener Arial instalada.
%==============================================================================
\documentclass[12pt,a4paper,oneside]{report}

%------------------------------------------------------------------ Tipografia
\usepackage{iftex}
\ifPDFTeX
  \usepackage[utf8]{inputenc}
  \usepackage[T1]{fontenc}
  \usepackage{helvet}                    % Helvetica ~ Arial
  \renewcommand{\familydefault}{\sfdefault}
\else
  \usepackage{fontspec}
  \setmainfont{Arial}
\fi

\usepackage[spanish,es-tabla,es-nodecimaldot]{babel}

%--------------------------------------------------------------------- Margenes
% d) izquierda 4 cm, derecha 2.5 cm  |  b) superior 4 cm  |  c) inferior 2.5 cm
\usepackage[a4paper,left=4cm,right=2.5cm,top=4cm,bottom=2.5cm,footskip=1.2cm]{geometry}

%---------------------------------------------------------------------- Paquetes
\usepackage{setspace}
\usepackage{graphicx}
\usepackage{titlesec}
\usepackage{fancyhdr}
\usepackage{enumitem}
\usepackage{array}
\usepackage{longtable}
\usepackage{float}
\usepackage{afterpage}
\usepackage[table]{xcolor}
\usepackage{pdflscape}
\usepackage{tikz}
\usetikzlibrary{positioning,arrows.meta,shapes.geometric,decorations.pathreplacing,calc,fit,backgrounds}
\definecolor{encabezado}{RGB}{255,255,255}
\definecolor{general}{RGB}{255,255,255}
\usepackage[font=normalsize,labelfont=bf,textfont=it,labelsep=newline,justification=raggedright,%
            singlelinecheck=false,skip=6pt]{caption}
\usepackage[hidelinks,breaklinks=true]{hyperref}
\usepackage{xurl}
\urlstyle{same}

% 1) Interlineado: espacio y medio (cambiar a \doublespacing si se exige doble)
\onehalfspacing
% \doublespacing

\setlength{\parindent}{1.25cm}
\setlength{\emergencystretch}{3em}
\sloppy

%------------------------------------------------- Numeracion de capitulos en romano
\renewcommand{\thechapter}{\Roman{chapter}}
\renewcommand{\thesection}{\arabic{chapter}.\arabic{section}}
\renewcommand{\thesubsection}{\arabic{chapter}.\arabic{section}.\arabic{subsection}}
\counterwithout{figure}{chapter}
\counterwithout{table}{chapter}
\setcounter{secnumdepth}{3}
\setcounter{tocdepth}{2}

%------------------------------------------------------ Formato de titulos (f, g)
% f) Capitulos y titulos: Arial 14, MAYUSCULA, negrita, centrado.
%    "CAPITULO I" centrado y debajo el titulo del capitulo, tambien centrado.
\titleformat{\chapter}[display]
  {\centering\fontsize{14}{18}\selectfont\bfseries}
  {CAPÍTULO \thechapter}
  {1.2\baselineskip}
  {\MakeUppercase}

\titleformat{name=\chapter,numberless}[display]
  {\centering\fontsize{14}{18}\selectfont\bfseries}
  {}
  {0pt}
  {\MakeUppercase}

% a) 8 cm entre el limite superior de la hoja y la primera linea de cada capitulo.
%    Como el margen superior ya es de 4 cm, se agregan 4 cm adicionales.
\titlespacing*{\chapter}{0pt}{4cm}{1.5\baselineskip}
\titlespacing*{name=\chapter,numberless}{0pt}{4cm}{1.5\baselineskip}

% g) Subtitulos: Arial 12, MAYUSCULA, negrita.
\titleformat{\section}
  {\fontsize{12}{15}\selectfont\bfseries\filright}
  {\thesection}{0.6em}{\MakeUppercase}
\titlespacing*{\section}{0pt}{1.6\baselineskip}{0.8\baselineskip}

% Sub-subtitulos: Arial 12 negrita (si el jurado exige mayuscula tambien aqui,
% agregar \MakeUppercase como cuarto argumento, igual que en \section).
\titleformat{\subsection}
  {\fontsize{12}{15}\selectfont\bfseries\filright}
  {\thesubsection}{0.6em}{}
\titlespacing*{\subsection}{0pt}{1.2\baselineskip}{0.6\baselineskip}

\titleformat{\subsubsection}
  {\fontsize{12}{15}\selectfont\bfseries\itshape\filright}
  {}{0pt}{}
\titlespacing*{\subsubsection}{0pt}{1\baselineskip}{0.5\baselineskip}

%----------------------------------------- j) Numeracion al pie, margen derecho
\pagestyle{fancy}
\fancyhf{}
\renewcommand{\headrulewidth}{0pt}
\fancyfoot[R]{\fontsize{11}{13}\selectfont\thepage}

\fancypagestyle{plain}{%
  \fancyhf{}%
  \renewcommand{\headrulewidth}{0pt}%
  \fancyfoot[R]{\fontsize{11}{13}\selectfont\thepage}%
}

%--------------------------------------------------- l) Nota al pie de figuras
% Uso: \notafig{Texto de la nota.}{Elaboración propia.}
\newcommand{\notafig}[2]{%
  \par\vspace{4pt}%
  \noindent\parbox{\textwidth}{%
    \setstretch{1.0}\small\raggedright\setlength{\parindent}{0pt}%
    \textit{Nota.} #1 #2\par}%
}

% Nota al pie de tablas (misma regla l, con ancho adaptable a paginas apaisadas)
% Uso: \notatab{Texto de la nota.}{Elaboración propia.}
\newcommand{\notatab}[2]{%
  \par\vspace{4pt}%
  \noindent\parbox{\linewidth}{%
    \setstretch{1.0}\small\raggedright\setlength{\parindent}{0pt}%
    \textit{Nota.} #1 #2\par}%
}

% Marcador de contenido pendiente de desarrollo (borrar en la version final)
\newcommand{\pendiente}[1]{%
  \begingroup\color{gray}\itshape\small [Pendiente de desarrollo: #1]\par\endgroup
}

%---------------------------------------------------- Entorno de referencias APA
\newenvironment{referenciasapa}
  {\begingroup
   \raggedright
   \setstretch{1.15}
   \setlength{\parindent}{-1.27cm}
   \setlength{\leftskip}{1.27cm}
   \setlength{\parskip}{10pt}}
  {\par\endgroup}

%==============================================================================
\begin{document}

%==============================================================================
%  PORTADA
%==============================================================================
\begin{titlepage}
\thispagestyle{empty}
\centering
\setstretch{1.2}

{\fontsize{14}{17}\selectfont\bfseries UNIVERSIDAD NACIONAL DE INGENIERÍA\par}
\vspace{0.6cm}
{\fontsize{12}{15}\selectfont FACULTAD DE INGENIERÍA INDUSTRIAL Y DE SISTEMAS\par}

\vspace{1.5cm}
% Reemplazar por el escudo de la UNI:
\includegraphics[width=5cm]{escudo_uni.png}

\vspace{2cm}
{\fontsize{12}{15}\selectfont TESIS PARA OPTAR EL GRADO ACADÉMICO DE BACHILLER EN\\ INGENIERÍA DE SISTEMAS\par}

\vspace{1.5cm}
{\fontsize{13}{16}\selectfont\bfseries ``Diseño de una Plataforma para la Creación de Agentes Conversacionales de Ventas Personalizados con Capacidades Multimodales para Microemprendimientos en Redes Sociales''\par}

\vspace{2cm}
{\fontsize{12}{15}\selectfont AUTOR\par}
\vspace{0.3cm}
{\fontsize{12}{15}\selectfont Miller Joaquin Obispo Velasquez\par}

\vfill
{\fontsize{12}{15}\selectfont Lima -- Perú\par}
{\fontsize{12}{15}\selectfont 2026\par}
\end{titlepage}

%==============================================================================
%  PAGINAS PRELIMINARES (numeracion romana)
%==============================================================================
\pagenumbering{roman}
\setcounter{page}{2}

\iffalse
%------------------------------------------------------------------- Dedicatoria
\chapter*{DEDICATORIA}
\addcontentsline{toc}{chapter}{DEDICATORIA}
\vspace{2cm}
\begin{flushright}
\begin{minipage}{0.6\textwidth}
\itshape

\end{minipage}
\end{flushright}

%---------------------------------------------------------------- Agradecimiento
\chapter*{AGRADECIMIENTO}
\addcontentsline{toc}{chapter}{AGRADECIMIENTO}


\fi

%----------------------------------------------------------------------- Resumen
% El resumen se incorporará en el último entregable.
\iffalse
\chapter*{RESUMEN}
\addcontentsline{toc}{chapter}{RESUMEN}
\fi


%------------------------------------------------------- Descriptores tematicos
\chapter*{DESCRIPTORES TEMÁTICOS}
\addcontentsline{toc}{chapter}{DESCRIPTORES TEMÁTICOS}

\begin{itemize}[leftmargin=1.5cm,itemsep=2pt]
  \item Agentes conversacionales
  \item Diseño de arquitectura de software
  \item Inteligencia artificial generativa
  \item Generación aumentada por recuperación (RAG)
  \item Visión por computador
  \item Sistemas de recomendación conversacional multimodal
  \item Microemprendimientos (MYPE)
  \item Comercio conversacional en redes sociales
\end{itemize}

%------------------------------------------------------------------------ Indice
\renewcommand{\contentsname}{ÍNDICE}
\renewcommand{\listfigurename}{ÍNDICE DE FIGURAS}
\renewcommand{\listtablename}{ÍNDICE DE TABLAS}
{\setstretch{1.15}
\tableofcontents
\newpage
\addcontentsline{toc}{chapter}{ÍNDICE DE FIGURAS}
\listoffigures
\newpage
\addcontentsline{toc}{chapter}{ÍNDICE DE TABLAS}
\listoftables
}

%==============================================================================
%  CAPITULO I
%==============================================================================
\cleardoublepage
\pagenumbering{arabic}
\setcounter{page}{1}

```
# Introducción

Esta investigación parte de una situación frecuente en el Perú: muchos microemprendedores venden sus productos por redes sociales y dedican buena parte de su tiempo a responder mensajes uno por uno. Este canal de venta sigue creciendo, pero las herramientas para gestionarlo son escasas, costosas o demasiado complicadas para quien no tiene formación técnica (Business Empresarial, 2025; Cámara Peruana de Comercio Electrónico, 2025).

```latex
%------------------------------------------------------------------------------
```
## Generalidades

### Contexto

El sector empresarial peruano está conformado, casi en su totalidad, por micro y pequeñas empresas. Según el Ministerio de la Producción (2025), al cierre de 2024 operaban en el país 2.33 millones de mipyme formales, lo que representó un aumento de 1.6% respecto del año anterior. Estas unidades constituyen el 99.3% de las empresas formales, generan el 89.1% del empleo privado y aportan el 22.7% del valor total de ventas del sector formal. Dentro de este conjunto, las microempresas son ampliamente mayoritarias, pues concentran cerca del 96% de las unidades y alrededor del 71% del empleo privado del país (Ministerio de la Producción, 2025).

El canal digital ha crecido con rapidez. La Cámara Peruana de Comercio Electrónico (CAPECE) reporta que en 2024 el comercio electrónico peruano movió aproximadamente US\$15\,600 millones, una cifra 21.2% mayor que la del año previo y equivalente al 5.5% del PBI; ese mismo año, 18.7 millones de peruanos compraron en línea (Cámara Peruana de Comercio Electrónico, 2025). Para este estudio, el dato más relevante es cómo se vende: de los cerca de 335\,000 comercios que operan por internet, solo el 8% tiene una tienda virtual propia, y la mayoría vende directamente por redes sociales y aplicaciones de mensajería, en lo que el propio gremio denomina ``ecommerce conversacional'' (Cámara Peruana de Comercio Electrónico, 2025).

En 2025, el Perú tiene alrededor de 30 millones de usuarios de redes sociales, y más del 80% de la población las usa a diario; entre las más empleadas figuran Facebook, TikTok y WhatsApp (eBIZ Latin America, 2025). Es lógico que los microemprendimientos vendan en estas plataformas, porque ahí están sus clientes.

En estos canales, la venta se construye dentro de una conversación. El cliente pregunta, negocia, pide fotos adicionales y confirma su pedido por mensajes en lenguaje natural, sin recorrer un catálogo ni llenar un formulario. La literatura describe esta dinámica como una elicitación dinámica de preferencias mediante interacciones de múltiples turnos y de ciclo cerrado, en la que las preferencias del comprador se precisan a lo largo del diálogo (Wu, 2024). En términos técnicos, lo que el microemprendedor hace a mano cada día equivale a operar un sistema de recomendación conversacional en tiempo real.

### Justificación de la investigación

#### Justificación económica

Los microemprendimientos peruanos necesitan crecer con recursos humanos y financieros limitados, y automatizar la atención al cliente con agentes conversacionales les ofrece una forma concreta de hacerlo. Según Lupiyoadi et al. (2025), la adopción de inteligencia artificial mejora la competitividad, la eficiencia y la capacidad de innovación de las micro, pequeñas y medianas empresas, y pesa cada vez más en su desempeño. En entornos productivos, los asistentes virtuales basados en RAG ya han reemplazado a la atención basada en reglas y sostienen un volumen mucho mayor de interacciones sin intervención humana directa (Yang et al., 2025). Para un microemprendimiento, esto significa atender a sus clientes también de noche, los fines de semana y los feriados sin ampliar la nómina, porque un chatbot puede operar sin interrupciones (Rizomyliotis et al., 2022).

También hay evidencia sobre los ingresos. Los enfoques multimodales, que integran señales visuales y textuales, elevan la relevancia y la precisión de las recomendaciones frente a los enfoques unimodales (Balachandran y Masum, 2025a), lo que permite convertir más consultas en ventas. Además, los asistentes de compra basados en IA generativa influyen de forma positiva en la experiencia del usuario, en su satisfacción y en su decisión de volver a comprar (Xie, 2026), algo importante para negocios que viven de clientes recurrentes.

Las capacidades multimodales tienen otro uso. La visión por computador aplicada a las imágenes de productos extrae de forma automática características como el color, la forma y la textura, que pueden alimentar modelos de predicción de ventas y dar datos más representativos para las decisiones comerciales (Liu y She, 2024). En el diseño propuesto, los atributos visuales que se extraen de las imágenes también son información que el negocio podría usar para conocer mejor lo que buscan sus clientes, algo que las soluciones basadas solo en texto no ofrecen. Su uso para predecir la demanda queda fuera del alcance de esta investigación.

#### Justificación social

Históricamente, las herramientas de automatización inteligente han estado al alcance de organizaciones con alta capacidad técnica y presupuestal. En el Perú, solo el 35% de las MYPE ha implementado alguna solución digital, y más del 60% sigue operando con procesos predominantemente manuales (Business Empresarial, 2025). A las limitaciones de infraestructura tecnológica se suma la complejidad de las herramientas disponibles, que suelen requerir conocimientos especializados ajenos al perfil habitual del microemprendedor.

Los estudios de adopción tecnológica ayudan a precisar qué necesita este usuario. En una extensión del modelo UTAUT aplicada a MIPYMEs y startups, la intención de adoptar inteligencia artificial en las MIPYMEs dependió de la utilidad esperada, de la inteligencia percibida de la herramienta y de las condiciones facilitadoras, es decir, de contar con recursos y soporte para usarla; estas últimas influyeron además en el uso efectivo (Lupiyoadi et al., 2025). Para estos negocios, por tanto, una herramienta de IA debe ser útil y, a la vez, venir acompañada del soporte necesario para ponerla en marcha.

Esta necesidad coincide con lo que se ha llamado democratización de la inteligencia artificial: ampliar su desarrollo y su uso más allá de los especialistas mediante plataformas sin código que reducen las barreras técnicas (Sundberg y Holmström, 2023). Esta investigación propone una plataforma pensada para el microemprendedor peruano, que muchas veces gestiona su negocio desde dispositivos móviles y sin formación en ingeniería de sistemas. El proyecto se alinea con iniciativas nacionales como el Programa Tu Empresa del Ministerio de la Producción, que promueve la digitalización accesible de las MYPE (Ministerio de la Producción, 2020), y con los lineamientos del PNUD en el Perú, que tratan la reducción de la brecha digital como un eje de competitividad e inclusión económica (Programa de las Naciones Unidas para el Desarrollo [PNUD], 2024).

### Delimitación de la investigación

Este trabajo se circunscribe al diseño de una plataforma para la creación de agentes conversacionales de ventas con capacidades multimodales (texto e imagen), es decir, a su arquitectura y a la especificación de sus componentes, y a la construcción de un producto mínimo viable funcional que la implementa. La plataforma está orientada a los microemprendimientos peruanos que comercializan sus productos a través de redes sociales y aplicaciones de mensajería, principalmente Facebook, Instagram, WhatsApp y TikTok.

#### Delimitación temática

El estudio se centra en automatizar la atención al cliente durante la etapa de preventa, esto es, resolver consultas sobre disponibilidad, características y precios de los productos, así como recomendar artículos a partir de texto e imágenes. Quedan fuera del alcance la gestión de pagos en línea, la logística de despacho, los procesos de posventa y la integración con sistemas de facturación electrónica, aspectos que podrán abordarse en investigaciones posteriores. El trabajo abarca el diseño completo de la solución, su implementación en un producto mínimo viable y su evaluación, y produce dos entregables:

<!-- lista: itemize [leftmargin=1.2cm,itemsep=6pt] -->
- La especificación de la arquitectura de la plataforma, que comprende sus componentes, las interfaces entre ellos y el modelo de despliegue. Es el artefacto tecnológico del estudio y sobre ella se evalúan los escenarios de calidad y el juicio de expertos.
- Un producto mínimo viable (PMV) funcional, entendido como la versión de un producto que permite obtener el mayor aprendizaje validado sobre sus usuarios con el menor esfuerzo (Ries, 2011). El PMV implementa la arquitectura en su alcance mínimo: un panel web sin código en el que el microemprendedor registra su catálogo a partir de fotografías y configura precios, políticas de envío y tono de comunicación, y el agente conversacional, que responde las consultas de preventa con generación aumentada por recuperación sobre ese catálogo e interpreta las imágenes que envía el cliente.
<!-- fin de lista -->

El PMV se ejecuta en un entorno controlado. El agente atiende por canales de prueba, una interfaz de chat web y un bot de Telegram, y se evalúa con las consultas reales del corpus. Quedan fuera del alcance el despliegue en producción, la integración con la API de WhatsApp Business y la prueba de campo con clientes reales.

#### Delimitación espacial

El levantamiento de requisitos se apoyará en un grupo reducido e intencional de microemprendimientos ubicados en Lima Metropolitana, pertenecientes a categorías con alto componente visual, como moda, calzado, accesorios y afines, por ser las que más se benefician del procesamiento multimodal de imágenes. La evaluación se realizará mediante pruebas del PMV con el corpus de consultas, pruebas de carga, escenarios de calidad, una prueba de usabilidad del panel de configuración y juicio de expertos. Los resultados se interpretarán dentro de este contexto específico y, en esta etapa, no pretenden generalizarse al universo total de MYPE del país.

#### Delimitación temporal

El estudio se desarrolla entre octubre y diciembre de 2026. En ese periodo se levantan los requisitos y el corpus de consultas, se construye el PMV y se realiza su evaluación.

```latex
%------------------------------------------------------------------------------
```
## Descripción del problema de investigación

### Situación actual

En la actualidad, la atención al cliente de estos microemprendimientos recae casi por completo en las personas. Uno o varios encargados atienden los mensajes, resuelven dudas sobre precios y disponibilidad y coordinan los pedidos en tiempo real a través de chats individuales; en muchos casos, el propio dueño es la única persona que atiende (Malvin et al., 2022). El resultado son tiempos de respuesta elevados, sobre todo fuera del horario laboral (en una microempresa que vende por WhatsApp, el promedio fue de 18.55 minutos por mensaje; Malvin et al., 2022), información inconsistente cuando varios operadores atienden un mismo canal y una carga de trabajo que, a partir de cierto punto, impide que el negocio crezca sin incorporar más personal.

Atender estos mensajes exige interpretar enunciados en lenguaje natural para identificar lo que el cliente desea en cada momento, y esa preferencia puede cambiar con cada mensaje (Fan et al., 2023). El microemprendedor cumple a la vez varias funciones que la investigación reciente modela como módulos distintos de un sistema de recomendación conversacional: estima lo que el cliente busca a partir de señales parciales, contrasta esa estimación con su inventario y corrige su interpretación según lo conversado (Wu, 2024). Todo esto ocurre en pocos segundos y, a menudo, en varios chats a la vez, por lo que los errores son casi inevitables.

Muchas consultas incluyen además una imagen. Los clientes suelen enviar fotos de productos de referencia para pedir algo parecido o verificar la disponibilidad, sobre todo en moda, calzado, accesorios y decoración, rubros en los que el color, la forma, la textura y el estilo pesan tanto como el precio. La investigación sobre recomendación en moda muestra que en estos rubros importa más la compatibilidad entre productos que su similitud genérica, y que las características visuales son las que más aportan al desempeño de los algoritmos (Deldjoo et al., 2024). Como los chatbots disponibles no analizan imágenes dentro de la conversación, estas consultas vuelven a manos de una persona y se pierde buena parte del beneficio de automatizar.

### Limitaciones de las soluciones existentes

Existen herramientas para automatizar la mensajería, como ManyChat, Tidio o los bots nativos de WhatsApp Business API, entre otras, pero se ajustan poco al perfil de usuario que interesa a esta investigación. Las cifras de adopción lo reflejan: solo alrededor de un tercio de las MYPE peruanas ha implementado alguna solución digital en su operación (Business Empresarial, 2025). Las razones más frecuentes se agrupan en cuatro limitaciones:

<!-- lista: itemize [leftmargin=1.2cm,itemsep=6pt] -->
- Requieren conocimientos técnicos para su configuración, una barrera para quienes no tienen formación en tecnología (Business Empresarial, 2025), en un segmento cuya adopción de inteligencia artificial depende de contar con recursos y soporte para usarla (Lupiyoadi et al., 2025).
- Operan sobre árboles de decisión que no se adaptan a consultas imprevistas (Vu et al., 2026), mientras que los asistentes basados en modelos de lenguaje y en generación aumentada por recuperación (RAG) atienden un rango mucho más amplio de situaciones (Yang et al., 2025).
- No procesan las imágenes que los clientes envían durante la compra, aunque combinar información visual y textual supera de forma significativa a los enfoques de una sola modalidad en la recomendación de productos (Balachandran y Masum, 2025a).
- No permiten adaptar la herramienta a cada negocio (catálogo, precios, políticas de envío y tono), pese a que los desafíos de la recomendación conversacional varían según la categoría de producto (Liu et al., 2023).
<!-- fin de lista -->

Hay además una limitación menos visible: la mayoría de los sistemas conversacionales se ha construido sobre datos sintéticos o generados en laboratorio, que se parecen poco a las conversaciones reales entre clientes y vendedores del comercio informal peruano (Liu et al., 2023). Esa distancia ayuda a explicar por qué estas herramientas fallan ante las preguntas espontáneas, ambiguas y cargadas de contexto local que son habituales en este entorno.

### Impacto del problema

Esta situación afecta las ventas y la relación con el cliente. La utilidad percibida y la capacidad de resolver las consultas definen la experiencia del cliente con un chatbot, y esa experiencia determina su satisfacción (Rizomyliotis et al., 2022); si la primera interacción es lenta, inconsistente o no puede procesar lo que el cliente pregunta, la satisfacción y la recompra se resienten (Xie, 2026). Los microemprendimientos que atienden sin estas herramientas pierden ventas y dependen del trabajo de una persona para crecer, un costo mayor en negocios donde el vínculo afectivo del cliente pesa en su satisfacción (Rizomyliotis et al., 2022).

### Formulación del problema

En resumen, los microemprendimientos peruanos que venden por redes sociales gestionan a mano un canal complejo, que consume mucho tiempo y es difícil de escalar, mientras que las herramientas de automatización disponibles son poco accesibles, rígidas e incapaces de procesar la información visual del intercambio comercial. Esta investigación se ocupa de esa distancia entre un canal de venta cada vez más importante y las herramientas disponibles para atenderlo.

A partir de este diagnóstico, el problema general se formula de la siguiente manera:

```latex
\begin{quote}
\itshape ¿Cómo diseñar la arquitectura de una plataforma que permita a los microemprendimientos crear agentes conversacionales de ventas personalizados, capaces de procesar texto e imágenes, e implementarla en un producto mínimo viable funcional, para automatizar de manera eficiente y accesible la atención al cliente en redes sociales?
\end{quote}

```
#### Problemas específicos

De la pregunta general se desprenden cuatro problemas específicos que orientan el desarrollo de la investigación:

<!-- lista: enumerate [leftmargin=1.2cm,itemsep=6pt] -->
1. ¿Qué arquitectura, implementada en un producto mínimo viable funcional, permite integrar un motor conversacional basado en generación aumentada por recuperación con un componente de visión por computador de forma eficiente y desplegable en entornos con recursos limitados?
2. ¿Cómo diseñar e implementar un módulo de personalización que adapte la plataforma al catálogo, los precios, las políticas de envío y el tono de cada negocio sin exigir conocimientos técnicos al microemprendedor?
3. ¿Cómo diseñar e implementar un componente multimodal que, mediante la fusión de representaciones visuales y textuales, mejore la resolución de las consultas con imágenes frente a un enfoque basado únicamente en texto?
4. ¿Cómo validar, mediante un producto mínimo viable funcional, que la arquitectura propuesta satisface los requisitos funcionales y de calidad esperados y resulta factible para los microemprendimientos?
<!-- fin de lista -->

```latex
%------------------------------------------------------------------------------
```
## Objetivos del estudio

### Objetivo general

Diseñar la arquitectura de una plataforma que permita a los microemprendimientos crear agentes conversacionales de ventas personalizados, capaces de procesar texto e imágenes, e implementarla en un producto mínimo viable funcional, con el fin de automatizar la atención al cliente en redes sociales de manera eficiente y accesible.

### Objetivos específicos

<!-- lista: enumerate [leftmargin=1.2cm,itemsep=6pt] -->
1. Diseñar la arquitectura de la plataforma e implementarla en un producto mínimo viable funcional, integrando el motor conversacional, apoyado en un enfoque de generación aumentada por recuperación que combine la recuperación de información y la generación de lenguaje, con el componente de visión por computador destinado al análisis de imágenes de productos.
2. Diseñar e implementar un módulo de personalización adaptable a cada negocio, que permita configurar el catálogo, los precios, las políticas de envío y el tono de comunicación sin requerir conocimientos técnicos del usuario.
3. Diseñar e implementar el componente multimodal para el análisis de imágenes, definiendo una estrategia de fusión de representaciones visuales y textuales orientada a mejorar la relevancia de las recomendaciones frente a los enfoques unimodales.
4. Validar la arquitectura propuesta mediante pruebas sobre el producto mínimo viable funcional, escenarios de calidad y juicio de expertos, verificando su adecuación a los requisitos funcionales y de calidad y su factibilidad para los microemprendimientos.
<!-- fin de lista -->

```latex
%------------------------------------------------------------------------------
```
## Matriz de consistencia {#sec:matriz}

La matriz de consistencia permite verificar que los problemas, los objetivos, el artefacto tecnológico con sus componentes e indicadores y la metodología estén alineados. Esta sección precisa primero el tratamiento de las hipótesis y luego define el artefacto y operacionaliza su evaluación. Después presenta la matriz, en la que cada problema específico se corresponde, fila por fila, con un objetivo, un componente del artefacto o su evaluación y sus indicadores, y termina con la definición de cada indicador.

### Consideración sobre las hipótesis {#subsec:sinhipotesis}

La presente investigación no formula hipótesis. La formulación de hipótesis depende del alcance del estudio: resulta necesaria en las investigaciones correlacionales y explicativas, cuyo propósito es probar una relación o un efecto entre variables, mientras que no se requiere en los estudios cuyo propósito no es pronosticar un hecho o un valor (Hernández-Sampieri y Mendoza, 2018). Este trabajo es de nivel propositivo y se inscribe en el paradigma de la investigación en ciencias del diseño, orientado a construir y evaluar un artefacto (Hevner et al., 2004): su producto es la arquitectura de la plataforma y el producto mínimo viable que la implementa, y su evaluación verifica si cumple criterios definidos de antemano. Esos criterios de validación se presentan en la sección~\ref{subsec:criterios}.

### Artefacto tecnológico, componentes e indicadores {#subsec:variables}

Al no plantearse una relación causal, la investigación no trabaja con variables, sino con un artefacto tecnológico en el sentido de la investigación en ciencias del diseño (Hevner et al., 2004): la arquitectura de una plataforma para la creación de agentes conversacionales de ventas personalizados con capacidades multimodales, implementada en un PMV funcional. El artefacto se descompone en tres componentes, cada uno asociado a un objetivo específico, y su evaluación forma una cuarta dimensión:

<!-- lista: itemize [leftmargin=1.2cm,itemsep=6pt] -->
- **D1. Arquitectura y motor conversacional basado en RAG (OE1):** integración de los componentes y eficiencia de la arquitectura implementada en entornos con recursos limitados.
- **D2. Personalización sin código (OE2):** capacidad del microemprendedor para configurar su agente sin conocimientos técnicos.
- **D3. Procesamiento multimodal de imágenes (OE3):** capacidad del componente para interpretar las imágenes y resolver las consultas de preventa dentro de la conversación.
- **D4. Evaluación del artefacto: validez y factibilidad (OE4):** adecuación del artefacto a los requisitos y su factibilidad para los microemprendimientos.
<!-- fin de lista -->

La división en componentes sigue dos marcos publicados. Gao et al. (2021) describen todo sistema de recomendación conversacional mediante tres componentes desacoplados: una interfaz que traduce los mensajes del usuario a una representación que la máquina procesa, un módulo de estrategia conversacional que coordina el diálogo y un motor de recomendación que modela las relaciones entre usuarios, productos y atributos y recupera la información necesaria. A su vez, Gao et al. (2023) organizan los sistemas RAG en tres partes: la recuperación, la generación y el aumento del contexto que une a ambas. En la propuesta, D1 reúne la estrategia conversacional y la generación apoyada en recuperación; D3 extiende la interfaz y el motor de recomendación para que interpreten las imágenes y recuperen productos a partir de ellas; y D2 corresponde a la capa sin código mediante la cual el negocio aporta el conocimiento que el motor recupera, en línea con las plataformas que acercan la inteligencia artificial a usuarios no especialistas (Sundberg y Holmström, 2023).

Cada indicador adopta una medida publicada. Las dimensiones D1 y D2 emplean las medidas de calidad del producto de la norma ISO/IEC 25023 (International Organization for Standardization [ISO], 2016b) y las de calidad en uso de la ISO/IEC 25022 (ISO, 2016a); la usabilidad percibida se mide con la escala SUS (Brooke, 1996); la validez del diseño, con el coeficiente V de Aiken (Aiken, 1985); y los escenarios y riesgos arquitectónicos, con el método ATAM (Kazman et al., 2000). El costo por conversación, que las normas no contemplan, se toma de la evaluación de plataformas conversacionales de Vu et al. (2026), y los indicadores de D3 aplican la medida de tareas completadas de la ISO/IEC 25022 a las consultas del corpus, tratadas como tareas del agente.

Las medidas se aplican sobre el PMV funcional y sobre la especificación de la arquitectura. Los indicadores de D1 y D3 se obtienen al ejecutar el PMV con las consultas del corpus y en pruebas de carga, de modo que los tiempos, las capacidades y los costos son valores medidos; los de D2, en la prueba de usabilidad del panel de configuración; y los de D4, en la evaluación del artefacto por el panel de expertos. La Tabla~\ref{tab:operacionalizacion} presenta la operacionalización y evaluación del artefacto, y la sección~\ref{subsec:indicadores} define cada indicador.

### Criterios de validación {#subsec:criterios}

El cumplimiento de los objetivos se verificará con los siguientes criterios, cuyos valores se toman de la literatura o se calculan con procedimientos publicados.

Para D1, el tiempo medio de respuesta (D1.3) no deberá superar los 10 segundos, límite a partir del cual el usuario deja de mantener la atención en el diálogo con el sistema (Nielsen, 1993); como referencia, un sistema de búsqueda de productos multimodal basado en RAG registró una latencia media de 1.9 segundos (Jadav, 2025). La capacidad de acceso simultáneo (D1.4) deberá ser igual o mayor que el número de conversaciones simultáneas que recibe el negocio en su hora de mayor demanda, calculado con la ley de Little como el producto de la tasa de llegada de conversaciones por la duración media de una conversación (Little, 1961), datos que se obtienen de los historiales de M1 y M2. El costo por conversación (D1.5) deberá ser menor que el costo de atenderla a mano, que se estima con la remuneración mínima vital, de S/~1\,230 mensuales desde octubre de 2026 (Ministerio de Trabajo y Promoción del Empleo, 2026), la jornada máxima de 48 horas semanales (Congreso Constituyente Democrático, 1993) y el tiempo de atención por conversación registrado en M1.

Para D2, el panel de configuración del PMV deberá alcanzar un puntaje SUS igual o superior a 68, valor que se emplea como promedio de referencia de la escala (Sauro y Lewis, 2016).

Para D3, la proporción de consultas resueltas sin intervención humana (D3.1) y la de consultas con imagen resueltas dentro de la conversación (D3.2) deberán ser iguales o superiores al 65%, tasa de éxito que alcanzó un sistema de búsqueda conversacional multimodal de moda en cinco turnos o menos (Vy et al., 2025). La ganancia frente a la versión solo textual (D3.3) deberá ser positiva, como se observó al comparar la fusión de texto e imagen con los enfoques de una sola modalidad (Balachandran y Masum, 2025a).

Para D4, todos los criterios evaluados por el panel deberán obtener un coeficiente V de Aiken igual o superior a 0.80 (Aiken, 1985; Escurra, 1988), y deberán satisfacerse todos los escenarios de calidad calificados como de importancia alta en el árbol de utilidad. En ATAM, los escenarios se priorizan según su importancia para el sistema y su dificultad, y los que no se satisfacen se registran como riesgos (Kazman et al., 2000).

### Matriz de consistencia de la investigación

La Tabla~\ref{tab:matriz} integra los elementos anteriores. Cada fila relaciona un problema con su objetivo y con el componente del artefacto, o su evaluación, y los indicadores que permiten verificar su cumplimiento; la metodología común a toda la investigación se desarrolla en la sección~\ref{sec:metodologia}.

```latex
\newgeometry{left=1.5cm,right=1.5cm,top=2.5cm,bottom=2.5cm,footskip=0.8cm}
\begin{landscape}
\begingroup
\setstretch{1.0}\footnotesize
\setlength{\tabcolsep}{4pt}
\renewcommand{\arraystretch}{1.1}
\setlength{\extrarowheight}{1pt}
\begin{longtable}{>{\raggedright\arraybackslash}p{2.1cm}
                  >{\raggedright\arraybackslash}p{2.9cm}
                  >{\raggedright\arraybackslash}p{2.9cm}
                  >{\raggedright\arraybackslash}p{2.1cm}
                  >{\raggedright\arraybackslash}p{4.1cm}
                  >{\raggedright\arraybackslash}p{5.9cm}
                  >{\raggedright\arraybackslash}p{2.6cm}}
\caption{Operacionalización y evaluación del artefacto tecnológico}
\label{tab:operacionalizacion}\\
\hline
\rowcolor{encabezado}
\textbf{Artefacto tecnológico} & \textbf{Definición conceptual} & \textbf{Definición operacional} & \textbf{Dimensión} & \textbf{Indicadores (unidad)} & \textbf{Fórmula} & \textbf{Fuente de la medida}\\
\hline
\endfirsthead
\caption[]{Operacionalización y evaluación del artefacto tecnológico (continuación)}\\
\hline
\rowcolor{encabezado}
\textbf{Artefacto tecnológico} & \textbf{Definición conceptual} & \textbf{Definición operacional} & \textbf{Dimensión} & \textbf{Indicadores (unidad)} & \textbf{Fórmula} & \textbf{Fuente de la medida}\\
\hline
\endhead
\hline
\endfoot
Arquitectura de una plataforma para la creación de agentes conversacionales de ventas personalizados con capacidades multimodales
&
Artefacto de software, especificado a nivel de arquitectura e implementado en un producto mínimo viable funcional, que permite a un microemprendimiento crear y configurar agentes conversacionales de ventas capaces de interpretar texto e imágenes y de responder con base en la información del propio negocio mediante generación aumentada por recuperación (Lewis et al., 2020; Gao et al., 2023), con el fin de automatizar la atención al cliente en la etapa de preventa.
&
Se operacionaliza en cuatro dimensiones, tres correspondientes a los componentes del artefacto y una a su evaluación. Sus indicadores adoptan medidas publicadas y se aplican sobre el PMV funcional y la especificación de la arquitectura, mediante matrices de trazabilidad, pruebas con el corpus de consultas reales, pruebas de carga, escenarios de calidad, la prueba de usabilidad y el juicio de expertos.
&
\textbf{D1.} Arquitectura y motor conversacional basado en RAG
&
D1.1 Completitud funcional de la arquitectura (\percentsign).\newline
D1.2 Acoplamiento de componentes (\percentsign).\newline
D1.3 Tiempo medio de respuesta (s).\newline
D1.4 Capacidad de acceso simultáneo (conversaciones).\newline
D1.5 Costo por conversación (S/).
&
D1.1 = (1 $-$ A/B) \(\times\) 100; A = requisitos funcionales sin componente asignado; B = requisitos funcionales especificados.\newline
D1.2 = (A/B) \(\times\) 100; A = componentes que pueden modificarse sin impacto en otros; B = componentes especificados como independientes.\newline
D1.3 = \(\Sigma\)\,A\textsubscript{i} / n; A\textsubscript{i} = tiempo de respuesta medido en la tarea i; n = tareas del escenario típico ejecutadas en el PMV.\newline
D1.4 = \(\Sigma\)\,A\textsubscript{i} / n; A\textsubscript{i} = máximo de conversaciones simultáneas atendidas por el PMV en el escenario de carga i; n = escenarios de carga.\newline
D1.5 = C / N; C = costo de infraestructura y de uso de modelos registrado en las pruebas; N = conversaciones atendidas en las pruebas.
&
D1.1: ISO/IEC 25023, FCp-1-G (ISO, 2016b).\newline
D1.2: ISO/IEC 25023, MMo-1-G (ISO, 2016b).\newline
D1.3: ISO/IEC 25023, PTb-1-G (ISO, 2016b).\newline
D1.4: ISO/IEC 25023, PCa-2-G (ISO, 2016b).\newline
D1.5: Vu et al. (2026).
\\ \cline{4-7}
& & &
\textbf{D2.} Personalización sin código
&
D2.1 Completitud funcional del módulo de personalización (\percentsign).\newline
D2.2 Tareas de configuración completadas (\percentsign).\newline
D2.3 Errores por tarea de configuración (n).\newline
D2.4 Tiempo de la tarea de configuración (min).\newline
D2.5 Usabilidad percibida del panel de configuración (SUS, 0--100).
&
D2.1 = (1 $-$ A/B) \(\times\) 100; A = parámetros del negocio que no pueden configurarse sin código; B = parámetros requeridos (catálogo, precios, políticas de envío y tono).\newline
D2.2 = (A/B) \(\times\) 100; A = tareas completadas correctamente sin ayuda; B = tareas intentadas.\newline
D2.3 = \(\Sigma\)\,A\textsubscript{j} / m; A\textsubscript{j} = errores del participante j en la tarea; m = participantes.\newline
D2.4 = \(\Sigma\)\,T\textsubscript{j} / m; T\textsubscript{j} = tiempo del participante j para completar la tarea con éxito; m = participantes que la completan.\newline
D2.5 = 2.5 \(\times\) [\(\Sigma\)(ítems impares $-$ 1) + \(\Sigma\)(5 $-$ ítems pares)].
&
D2.1: ISO/IEC 25023, FCp-1-G (ISO, 2016b).\newline
D2.2: ISO/IEC 25022, Ef-1-G (ISO, 2016a).\newline
D2.3: ISO/IEC 25022, Ef-3-G (ISO, 2016a).\newline
D2.4: ISO/IEC 25022, Ey-1-G (ISO, 2016a).\newline
D2.5: Brooke (1996).
\\ \cline{4-7}
& & &
\textbf{D3.} Procesamiento multimodal de imágenes
&
D3.1 Consultas del corpus resueltas sin intervención humana (\percentsign).\newline
D3.2 Consultas con imagen resueltas dentro de la conversación (\percentsign).\newline
D3.3 Ganancia frente a una versión solo textual en consultas con imagen (puntos porcentuales).
&
D3.1 = (A/B) \(\times\) 100; A = consultas que el PMV resuelve por completo sin intervención humana; B = consultas del corpus evaluadas.\newline
D3.2 = (A/B) \(\times\) 100; A = consultas con imagen que el PMV resuelve dentro de la conversación; B = consultas con imagen del corpus.\newline
D3.3 = D3.2\textsubscript{multimodal} $-$ D3.2\textsubscript{solo texto}; ambos medidos sobre las mismas consultas con imagen, con el componente de visión activado y desactivado.
&
D3.1 y D3.2: ISO/IEC 25022, Ef-1-G, aplicada a las consultas como tareas del agente (ISO, 2016a).\newline
D3.3: diferencia entre dos valores de D3.2.
\\ \cline{4-7}
& & &
\textbf{D4.} Evaluación del artefacto: validez y factibilidad
&
D4.1 Coeficiente V de Aiken por criterio: pertinencia, coherencia, suficiencia y factibilidad (0--1).\newline
D4.2 Escenarios de importancia alta satisfechos (\percentsign).\newline
D4.3 Riesgos arquitectónicos identificados (n).
&
D4.1 = S / [n(c $-$ 1)]; S = \(\Sigma\)(valoración $-$ valor mínimo); n = expertos; c = valores de la escala.\newline
D4.2 = (A/B) \(\times\) 100; A = escenarios de importancia alta satisfechos; B = escenarios de importancia alta del árbol de utilidad.\newline
D4.3 = n.º de riesgos registrados en la evaluación de escenarios.
&
D4.1: Aiken (1985); Escurra (1988).\newline
D4.2 y D4.3: Kazman et al. (2000).
\\ \hline
\end{longtable}
\endgroup
\vspace{-6pt}
\notatab{RAG = generación aumentada por recuperación; SUS = System Usability Scale. ISO/IEC 25022 e ISO/IEC 25023 son las normas de medición de la calidad en uso y de la calidad del producto de software, respectivamente; los códigos (FCp-1-G, Ef-1-G, etc.) identifican cada medida en la norma. Las medidas se aplican sobre el producto mínimo viable (PMV) funcional y la especificación de la arquitectura; los tiempos, capacidades y costos de D1 se miden en las pruebas del PMV. Ítems impares y pares = respuestas de 1 a 5 al cuestionario SUS. Las técnicas e instrumentos se detallan en la sección~\ref{sec:metodologia}.}{Elaboración propia, con medidas tomadas de las fuentes indicadas en la última columna.}

\vspace{18pt}
\begingroup
\setstretch{1.0}\footnotesize
\setlength{\tabcolsep}{4pt}
\renewcommand{\arraystretch}{1.1}
\setlength{\extrarowheight}{1pt}
\begin{longtable}{>{\raggedright\arraybackslash}p{5.6cm}
                  >{\raggedright\arraybackslash}p{5.6cm}
                  >{\raggedright\arraybackslash}p{4.3cm}
                  >{\raggedright\arraybackslash}p{7.5cm}}
\caption{Matriz de consistencia de la investigación}
\label{tab:matriz}\\
\hline
\rowcolor{encabezado}
\textbf{Problemas} & \textbf{Objetivos} & \textbf{Artefacto tecnológico / componentes} & \textbf{Indicadores}\\
\hline
\endfirsthead
\caption[]{Matriz de consistencia de la investigación (continuación)}\\
\hline
\rowcolor{encabezado}
\textbf{Problemas} & \textbf{Objetivos} & \textbf{Artefacto tecnológico / componentes} & \textbf{Indicadores}\\
\hline
\endhead
\hline
\endfoot
%--------------------------------------------------------------- General
\rowcolor{general}
\textbf{Problema general}\newline
¿Cómo diseñar la arquitectura de una plataforma que permita a los microemprendimientos crear agentes conversacionales de ventas personalizados, capaces de procesar texto e imágenes, e implementarla en un producto mínimo viable funcional, para automatizar de manera eficiente y accesible la atención al cliente en redes sociales?
&
\textbf{Objetivo general}\newline
Diseñar la arquitectura de una plataforma que permita a los microemprendimientos crear agentes conversacionales de ventas personalizados, capaces de procesar texto e imágenes, e implementarla en un producto mínimo viable funcional, con el fin de automatizar la atención al cliente en redes sociales de manera eficiente y accesible.
&
\textbf{Artefacto:} Arquitectura de una plataforma para la creación de agentes conversacionales de ventas personalizados con capacidades multimodales.
&
Componentes D1 a D3 y evaluación D4 (detalle en las filas siguientes y en la Tabla~\ref{tab:operacionalizacion}).
\\ \hline
%--------------------------------------------------------------- E1
\textbf{PE1}\newline
¿Qué arquitectura, implementada en un producto mínimo viable funcional, permite integrar un motor conversacional basado en generación aumentada por recuperación con un componente de visión por computador de forma eficiente y desplegable en entornos con recursos limitados?
&
\textbf{OE1}\newline
Diseñar la arquitectura de la plataforma e implementarla en un producto mínimo viable funcional, integrando el motor conversacional, apoyado en un enfoque de generación aumentada por recuperación que combine la recuperación de información y la generación de lenguaje, con el componente de visión por computador destinado al análisis de imágenes de productos.
&
\textbf{D1.} Arquitectura y motor conversacional basado en RAG
&
D1.1 Completitud funcional de la arquitectura (\percentsign)\newline
D1.2 Acoplamiento de componentes (\percentsign)\newline
D1.3 Tiempo medio de respuesta (s); criterio: $\leq$~10\,s\newline
D1.4 Capacidad de acceso simultáneo (conversaciones); criterio: $\geq$ demanda pico (ley de Little)\newline
D1.5 Costo por conversación (S/); criterio: $<$ costo de la atención manual
\\ \hline
%--------------------------------------------------------------- E2
\textbf{PE2}\newline
¿Cómo diseñar e implementar un módulo de personalización que adapte la plataforma al catálogo, los precios, las políticas de envío y el tono de cada negocio sin exigir conocimientos técnicos al microemprendedor?
&
\textbf{OE2}\newline
Diseñar e implementar un módulo de personalización adaptable a cada negocio, que permita configurar el catálogo, los precios, las políticas de envío y el tono de comunicación sin requerir conocimientos técnicos del usuario.
&
\textbf{D2.} Personalización sin código
&
D2.1 Completitud funcional del módulo de personalización (\percentsign)\newline
D2.2 Tareas de configuración completadas (\percentsign)\newline
D2.3 Errores por tarea de configuración (n)\newline
D2.4 Tiempo de la tarea de configuración (min)\newline
D2.5 Usabilidad percibida del panel de configuración (SUS, 0--100); criterio: $\geq$~68
\\ \hline
%--------------------------------------------------------------- E3
\textbf{PE3}\newline
¿Cómo diseñar e implementar un componente multimodal que, mediante la fusión de representaciones visuales y textuales, mejore la resolución de las consultas con imágenes frente a un enfoque basado únicamente en texto?
&
\textbf{OE3}\newline
Diseñar e implementar el componente multimodal para el análisis de imágenes, definiendo una estrategia de fusión de representaciones visuales y textuales orientada a mejorar la relevancia de las recomendaciones frente a los enfoques unimodales.
&
\textbf{D3.} Procesamiento multimodal de imágenes
&
D3.1 Consultas del corpus resueltas sin intervención humana (\percentsign); criterio: $\geq$~65\%\newline
D3.2 Consultas con imagen resueltas dentro de la conversación (\percentsign); criterio: $\geq$~65\%\newline
D3.3 Ganancia frente a una versión solo textual en consultas con imagen (puntos porcentuales); criterio: $>$~0
\\ \hline
%--------------------------------------------------------------- E4
\textbf{PE4}\newline
¿Cómo validar, mediante un producto mínimo viable funcional, que la arquitectura propuesta satisface los requisitos funcionales y de calidad esperados y resulta factible para los microemprendimientos?
&
\textbf{OE4}\newline
Validar la arquitectura propuesta mediante pruebas sobre el producto mínimo viable funcional, escenarios de calidad y juicio de expertos, verificando su adecuación a los requisitos funcionales y de calidad y su factibilidad para los microemprendimientos.
&
\textbf{D4.} Evaluación del artefacto: validez y factibilidad\par\vspace{3pt}
(Evalúa en conjunto los componentes D1, D2 y D3.)
&
D4.1 V de Aiken por criterio: pertinencia, coherencia, suficiencia y factibilidad (0--1); criterio: $\geq$~0.80\newline
D4.2 Escenarios de importancia alta satisfechos (\percentsign); criterio: 100\%\newline
D4.3 Riesgos arquitectónicos identificados (n)
\\ \hline
\end{longtable}
\endgroup
\vspace{-6pt}
\notatab{PE = problema específico; OE = objetivo específico; D1 a D3 = componentes del artefacto; D4 = evaluación del artefacto; SUS = System Usability Scale. Sin columna de hipótesis por tratarse de una investigación de nivel propositivo (sección~\ref{subsec:sinhipotesis}).}{Elaboración propia.}
\end{landscape}
\restoregeometry

```
### Definición de los indicadores {#subsec:indicadores}

Las Tablas~\ref{tab:operacionalizacion} y~\ref{tab:matriz} resumen los indicadores. A continuación se define cada uno: qué mide, cómo se obtiene el dato y cómo se interpreta.

#### D1. Arquitectura y motor conversacional basado en RAG

```latex
\textbf{D1.1 Completitud funcional de la arquitectura.} Mide qué proporción de los requisitos funcionales obtenidos en el levantamiento de requisitos queda asignada a al menos un componente de la arquitectura. Se calcula con la medida FCp-1-G de la ISO/IEC 25023 (ISO, 2016b) sobre una matriz de trazabilidad entre requisitos y componentes, donde A es el número de requisitos sin componente asignado y B el total de requisitos especificados. Un valor de 100\% indica que ningún requisito queda sin atender en el diseño.

\textbf{D1.2 Acoplamiento de componentes.} Evalúa la modularidad de la arquitectura: qué proporción de los componentes que deben ser independientes puede modificarse sin afectar a otros. Se aplica la medida MMo-1-G (ISO, 2016b) sobre la vista de componentes y sus interfaces. Interesa sobre todo en el motor conversacional y en el componente de visión, cuyos modelos pueden cambiar de versión o de proveedor, una dificultad que Yang et al. (2025) identificaron al mantener su asistente basado en RAG.

\textbf{D1.3 Tiempo medio de respuesta.} Mide cuánto tarda el PMV en responder una consulta del escenario típico, desde que recibe el mensaje hasta que envía la respuesta. Sigue la medida PTb-1-G (ISO, 2016b): cada tarea del escenario se ejecuta en el PMV, se registra su tiempo total, que incluye el análisis de la imagen, la recuperación y la generación, y se promedia sobre las n tareas. El criterio es no superar los 10 segundos (Nielsen, 1993).

\textbf{D1.4 Capacidad de acceso simultáneo.} Mide cuántas conversaciones puede atender el PMV al mismo tiempo con el modelo de despliegue propuesto. Sigue la medida PCa-2-G (ISO, 2016b): en cada escenario de la prueba de carga se registra el máximo de conversaciones simultáneas que el PMV atiende, y el indicador es el promedio entre escenarios. El resultado se compara con la demanda pico del negocio, que según la ley de Little equivale a la tasa de llegada de conversaciones multiplicada por su duración media (Little, 1961).

\textbf{D1.5 Costo por conversación.} Expresa el costo operativo de atender una conversación, métrica que Vu et al. (2026) emplean para comparar configuraciones de agentes conversacionales. Se obtiene al dividir el costo de infraestructura y de uso de modelos registrado durante las pruebas del PMV entre el número de conversaciones atendidas. El resultado se contrasta con los volúmenes mensuales de un microemprendimiento típico, registrados en el levantamiento de requisitos, y con el costo de atender la misma conversación a mano, calculado a partir de la remuneración mínima vital, para juzgar si la solución es asequible para este segmento.

```
#### D2. Personalización sin código

```latex
\textbf{D2.1 Completitud funcional del módulo de personalización.} Mide qué proporción de los parámetros que un negocio necesita configurar (catálogo, precios, políticas de envío y tono de comunicación) puede configurarse sin escribir código. Aplica la medida FCp-1-G (ISO, 2016b) sobre el panel de configuración del PMV; un valor de 100\% indica que ningún parámetro requerido exige conocimientos técnicos.

\textbf{D2.2 Tareas de configuración completadas.} En la prueba de usabilidad, cada microemprendedor de M1 recibe tareas de configuración, como cargar productos o definir las políticas de envío, y se registra si las completa correctamente sin ayuda. El indicador sigue la medida Ef-1-G de la ISO/IEC 25022 (ISO, 2016a) y expresa la eficacia del módulo.

\textbf{D2.3 Errores por tarea de configuración.} Cuenta, durante las mismas tareas, las acciones incorrectas de cada participante, como completar un campo equivocado o abandonar un paso, y las promedia entre participantes. Sigue la medida Ef-3-G (ISO, 2016a) y ayuda a ubicar las pantallas del panel que generan confusión.

\textbf{D2.4 Tiempo de la tarea de configuración.} Registra el tiempo que cada participante emplea en completar con éxito la configuración de un agente y lo promedia entre quienes la completan, según la medida Ey-1-G (ISO, 2016a). Mide la eficiencia del módulo e indica si la configuración inicial es viable para un microemprendedor con poco tiempo disponible.

\textbf{D2.5 Usabilidad percibida del panel de configuración.} Al terminar las tareas, cada participante responde el cuestionario SUS, de diez ítems con escala de 1 a 5, cuyo puntaje se calcula con la fórmula de Brooke (1996) y va de 0 a 100. El panel cumple el criterio si el promedio es igual o superior a 68, valor de referencia de la escala (Sauro y Lewis, 2016).

```
#### D3. Procesamiento multimodal de imágenes

```latex
\textbf{D3.1 Consultas del corpus resueltas sin intervención humana.} Cada consulta de preventa del corpus M2 se envía al PMV y se verifica si este la resuelve por completo, con una respuesta correcta según el catálogo del negocio, sin derivarla a una persona. El indicador adapta la medida de tareas completadas (Ef-1-G) de la ISO/IEC 25022 (ISO, 2016a), al tratar cada consulta como una tarea del agente, y se registra en la ficha de codificación de consultas.

\textbf{D3.2 Consultas con imagen resueltas dentro de la conversación.} Aplica el mismo procedimiento solo a las consultas en las que el cliente envía una imagen, por ejemplo una foto de referencia para pedir un producto parecido. Mide de forma directa la capacidad del componente multimodal, que es el aporte central del OE3. Para D3.1 y D3.2, el criterio es alcanzar al menos el 65\%, tasa de éxito reportada por Vy et al. (2025) para la búsqueda conversacional multimodal de moda.

\textbf{D3.3 Ganancia frente a una versión solo textual.} Compara el valor de D3.2 del PMV con el que obtiene el mismo PMV con el componente de visión desactivado, sobre las mismas consultas con imagen. La diferencia, en puntos porcentuales, indica cuántas consultas adicionales resuelve el enfoque multimodal y responde a lo planteado en el PE3; el criterio es que sea positiva.

```
#### D4. Evaluación del artefacto: validez y factibilidad

```latex
\textbf{D4.1 Coeficiente V de Aiken.} Cada experto del panel M3 valora el diseño de la arquitectura y su cobertura de los requisitos funcionales en cuatro criterios (pertinencia, coherencia, suficiencia y factibilidad) con una escala ordinal en la ficha de validación. El funcionamiento del PMV queda fuera de esta valoración, porque se mide con las pruebas del corpus y de carga. Para cada criterio se calcula el coeficiente V de Aiken (1985), que va de 0 a 1, y se considera válido el criterio que alcanza un valor igual o superior a 0.80 (Escurra, 1988).

\textbf{D4.2 Escenarios de importancia alta satisfechos.} Siguiendo el método ATAM (Kazman et al., 2000), los requisitos de calidad se expresan como escenarios concretos, con su estímulo, su contexto y la respuesta esperada, y se priorizan en un árbol de utilidad según su importancia y su dificultad. El indicador es la proporción de escenarios de importancia alta que la arquitectura satisface según el análisis y las mediciones del PMV, y el criterio es que se satisfagan todos.

\textbf{D4.3 Riesgos arquitectónicos identificados.} Cuenta las decisiones de diseño que, durante la evaluación de escenarios, podrían impedir que se cumpla un requisito de calidad; ATAM registra estos riesgos como uno de sus resultados principales (Kazman et al., 2000). El indicador no tiene un valor objetivo, pero cada riesgo se documenta junto con la forma de mitigarlo.


%------------------------------------------------------------------------------
```
## Antecedentes investigativos {#sec:antecedentes}

Los antecedentes se construyeron mediante una búsqueda bibliográfica reproducible, con el fin de actualizar la literatura sobre el problema y la solución propuesta, comparar los estudios con criterios comunes e identificar una brecha sustentada en la evidencia. La sección describe cómo se buscaron y seleccionaron los estudios, los compara en una matriz, los sintetiza críticamente por líneas de investigación y formula la brecha que la propuesta busca cubrir.

```latex
%..............................................................................
```
### Estrategia de búsqueda {#subsec:estrategia}

#### Bases de datos y periodo

La búsqueda se realizó en cuatro bases de datos académicas: Scopus, Web of Science (colección principal), IEEE Xplore y SpringerLink. Las tres primeras se consultaron mediante el acceso institucional de la Universidad Nacional de Ingeniería; SpringerLink permite buscar y exportar resultados sin suscripción. Se eligieron por cubrir, en conjunto, las principales revistas y conferencias de ciencias de la computación, sistemas de información y comercio electrónico.

Las búsquedas se ejecutaron los días 23 y 24 de septiembre de 2026 y se limitaron a publicaciones de 2021 a 2026. Este periodo cubre la consolidación de la generación aumentada por recuperación (Lewis et al., 2020) y la difusión de los modelos de lenguaje conversacionales a partir de 2022, que son la base tecnológica de la propuesta, y corresponde a una ventana de cinco años.

#### Consultas

Se formularon seis consultas, una por cada línea de investigación relacionada con el problema o con la solución. Cada consulta combina, mediante operadores booleanos, bloques de conceptos con sus sinónimos en inglés; se emplearon comillas para las frases exactas y el truncamiento (\*) para cubrir variantes de una misma palabra. La Tabla~\ref{tab:consultas} presenta las cadenas en la sintaxis de Scopus; en las demás bases se conservaron los mismos bloques de conceptos y se ajustó la sintaxis a los operadores y límites de cada una.

```latex
\begingroup
\setstretch{1.0}\small
\setlength{\tabcolsep}{4pt}
\renewcommand{\arraystretch}{1.15}
\begin{longtable}{>{\raggedright\arraybackslash}p{1.1cm}
                  >{\raggedright\arraybackslash}p{3.2cm}
                  >{\raggedright\arraybackslash}p{9.1cm}}
\caption{Consultas de búsqueda por línea de investigación (sintaxis de Scopus)}
\label{tab:consultas}\\
\hline
\rowcolor{encabezado}
\textbf{ID} & \textbf{Línea de investigación} & \textbf{Cadena de búsqueda}\\
\hline
\endfirsthead
\caption[]{Consultas de búsqueda por línea de investigación (continuación)}\\
\hline
\rowcolor{encabezado}
\textbf{ID} & \textbf{Línea de investigación} & \textbf{Cadena de búsqueda}\\
\hline
\endhead
\hline
\endfoot
Q1 & L1. Recomendación conversacional multimodal &
\footnotesize\texttt{TITLE-ABS-KEY ( ( \textquotedbl{}conversational recommend*\textquotedbl{} OR \textquotedbl{}interactive recommend*\textquotedbl{} OR \textquotedbl{}dialog-based recommend*\textquotedbl{} OR \textquotedbl{}conversational shopping\textquotedbl{} ) AND ( multimodal OR \textquotedbl{}multi-modal\textquotedbl{} OR visual OR image* ) )}\\ \hline
Q2 & L2. Visión por computador y multimodalidad en comercio electrónico &
\footnotesize\texttt{TITLE-ABS-KEY ( ( multimodal OR \textquotedbl{}multi-modal\textquotedbl{} OR \textquotedbl{}vision-language\textquotedbl{} OR \textquotedbl{}computer vision\textquotedbl{} OR \textquotedbl{}visual search\textquotedbl{} ) AND ( \textquotedbl{}product recommend*\textquotedbl{} OR \textquotedbl{}product retrieval\textquotedbl{} OR \textquotedbl{}product search\textquotedbl{} ) AND ( \textquotedbl{}e-commerce\textquotedbl{} OR ecommerce OR retail OR fashion ) )}\\ \hline
Q3 & L3. Asistentes conversacionales basados en RAG &
\footnotesize\texttt{TITLE-ABS-KEY ( ( \textquotedbl{}retrieval-augmented generation\textquotedbl{} OR \textquotedbl{}retrieval augmented generation\textquotedbl{} ) AND ( chatbot* OR \textquotedbl{}virtual assistant*\textquotedbl{} OR \textquotedbl{}conversational agent*\textquotedbl{} OR \textquotedbl{}shopping assistant*\textquotedbl{} ) AND ( \textquotedbl{}e-commerce\textquotedbl{} OR ecommerce OR \textquotedbl{}customer service\textquotedbl{} OR \textquotedbl{}customer support\textquotedbl{} OR retail ) )}\\ \hline
Q4b & L4. Adopción de chatbots e IA generativa en micro y pequeñas empresas &
\footnotesize\texttt{TITLE-ABS-KEY ( ( chatbot* OR \textquotedbl{}conversational agent*\textquotedbl{} OR \textquotedbl{}virtual assistant*\textquotedbl{} OR \textquotedbl{}generative AI\textquotedbl{} OR \textquotedbl{}generative artificial intelligence\textquotedbl{} OR \textquotedbl{}large language model*\textquotedbl{} OR ChatGPT ) AND ( SMEs OR SME OR MSME* OR \textquotedbl{}small business*\textquotedbl{} OR \textquotedbl{}small and medium-sized enterprise*\textquotedbl{} OR microenterprise* OR \textquotedbl{}micro-enterprise*\textquotedbl{} ) AND ( adoption OR acceptance OR UTAUT OR \textquotedbl{}intention to use\textquotedbl{} ) )}\\ \hline
Q5b & L5. Plataformas sin código para crear agentes conversacionales &
\footnotesize\texttt{TITLE-ABS-KEY ( ( \textquotedbl{}no-code\textquotedbl{} OR \textquotedbl{}no code\textquotedbl{} OR \textquotedbl{}low-code\textquotedbl{} OR \textquotedbl{}low code\textquotedbl{} OR \textquotedbl{}end-user development\textquotedbl{} OR \textquotedbl{}chatbot builder*\textquotedbl{} OR \textquotedbl{}bot builder*\textquotedbl{} ) AND ( chatbot* OR \textquotedbl{}conversational agent*\textquotedbl{} OR \textquotedbl{}virtual assistant*\textquotedbl{} OR \textquotedbl{}large language model*\textquotedbl{} ) )}\\ \hline
Q6 & L6. Comercio social y conversacional en pequeños negocios &
\footnotesize\texttt{TITLE-ABS-KEY ( ( \textquotedbl{}social commerce\textquotedbl{} OR \textquotedbl{}conversational commerce\textquotedbl{} OR WhatsApp OR Instagram ) AND ( chatbot* OR \textquotedbl{}conversational agent*\textquotedbl{} OR \textquotedbl{}artificial intelligence\textquotedbl{} ) AND ( SMEs OR SME OR MSME* OR \textquotedbl{}small business*\textquotedbl{} OR entrepreneur* OR microenterprise* ) )}\\ \hline
\end{longtable}
\endgroup
\vspace{-6pt}
\notatab{A todas las cadenas se añadió el filtro de años \texttt{AND PUBYEAR > 2020} \texttt{AND PUBYEAR < 2027}. La búsqueda se aplicó al título, el resumen y las palabras clave.}{Elaboración propia.}
```

Las líneas L5 y L6 se incluyeron para cubrir, respectivamente, la personalización sin código que plantea el segundo objetivo específico y el contexto de venta por redes sociales en el que se sitúa el problema.

#### Reformulación de dos consultas

Las versiones iniciales de las consultas de las líneas L4 y L5 resultaron demasiado amplias. La consulta Q4 original, que aceptaba el término ``inteligencia artificial'' en general, devolvió 2\,021 registros tras filtros en las cuatro bases, en su mayoría referidos a usos de la inteligencia artificial ajenos a la atención al cliente, como la gestión de cadenas de suministro, las finanzas o la ciberseguridad de las pequeñas empresas; entre los registros con resumen, solo alrededor del 15% mencionaba chatbots o inteligencia artificial generativa. La consulta Q5 original devolvió 857 registros, porque el término *chatbot platform* recuperaba cualquier chatbot aplicado, aunque no tuviera relación con el desarrollo sin código. Ambas se reformularon antes de revisar los resultados: Q4b exige un término referido a chatbots o a inteligencia artificial generativa, y Q5b elimina *chatbot platform* y exige un término de desarrollo sin código o de bajo código. Las consultas originales y sus resultados se conservan en el registro de búsqueda, pero sus registros no pasaron a la depuración.

#### Registro de la búsqueda

Cada búsqueda se registró con su fecha, la cadena exacta, los filtros aplicados, el número de resultados antes y después de los filtros y el número de registros exportados. Los filtros fueron: periodo 2021--2026; tipo de documento artículo de revista, artículo de conferencia o revisión; idioma inglés o español; y, en SpringerLink, que busca en el texto completo, la disciplina Ciencias de la Computación. La Tabla~\ref{tab:resultados_busqueda} resume los resultados por base y consulta.

```latex
\begin{table}[!htb]
\centering
\caption{Resultados de la búsqueda por base de datos y consulta}
\label{tab:resultados_busqueda}
\setstretch{1.0}\small
\footnotesize
\setlength{\tabcolsep}{4pt}
\renewcommand{\arraystretch}{1.2}
\begin{tabular}{lccccc}
\hline
\rowcolor{encabezado}
\textbf{Consulta} & \textbf{Scopus} & \textbf{Web of Science} & \textbf{IEEE Xplore} & \textbf{SpringerLink} & \textbf{Total}\\
\hline
Q1 & 82 / 59 & 26 / 18 & 12 / 10 & 236 / 83 & 356 / 170\\
Q2 & 161 / 142 & 28 / 28 & 54 / 45 & 338 / 108 & 581 / 323\\
Q3 & 72 / 64 & 5 / 5 & 74 / 68 & 354 / 104 & 505 / 241\\
Q4b & 197 / 140 & 78 / 78 & 47 / 40 & 1\,156 / 174 & 1\,478 / 432\\
Q5b & 381 / 330 & 93 / 91 & 70 / 50 & 676 / 182 & 1\,220 / 653\\
Q6 & 23 / 17 & 3 / 3 & 4 / 4 & 448 / 25 & 478 / 49\\
\hline
\textbf{Total} & \textbf{916 / 752} & \textbf{233 / 223} & \textbf{261 / 217} & \textbf{3\,208 / 676} & \textbf{4\,618 / 1\,868}\\
\hline
\end{tabular}
\notafig{Cada celda indica los resultados brutos / los resultados tras aplicar los filtros. No se incluyen las consultas Q4 y Q5 originales, reemplazadas por Q4b y Q5b.}{Elaboración propia.}
\end{table}



%..............................................................................
```
### Criterios de selección {#subsec:criterios_seleccion}

Los criterios de inclusión y de exclusión se definieron antes de revisar los resultados y se aplicaron de manera uniforme a todos los registros. Se presentan en la Tabla~\ref{tab:criterios_seleccion}.

```latex
\begingroup
\setstretch{1.0}\small
\setlength{\tabcolsep}{4pt}
\renewcommand{\arraystretch}{1.15}
\begin{longtable}{>{\raggedright\arraybackslash}p{1.35cm}
                  >{\raggedright\arraybackslash}p{6.65cm}
                  >{\raggedright\arraybackslash}p{5.4cm}}
\caption{Criterios de inclusión y exclusión}
\label{tab:criterios_seleccion}\\
\hline
\rowcolor{encabezado}
\textbf{Código} & \textbf{Criterio} & \textbf{Justificación}\\
\hline
\endfirsthead
\caption[]{Criterios de inclusión y exclusión (continuación)}\\
\hline
\rowcolor{encabezado}
\textbf{Código} & \textbf{Criterio} & \textbf{Justificación}\\
\hline
\endhead
\hline
\endfoot
\multicolumn{3}{l}{\cellcolor{general}\textbf{Criterios de inclusión}}\\ \hline
IC1 & Artículo de revista revisada por pares, artículo de conferencia revisado por pares, revisión sistemática o tesis de grado o posgrado. & Asegura la calidad de las fuentes; las tesis se admiten por el detalle metodológico que ofrecen y para cubrir el contexto nacional.\\ \hline
IC2 & Publicado entre 2021 y 2026. & Periodo de consolidación de RAG y de los modelos de lenguaje conversacionales.\\ \hline
IC3 & Escrito en inglés o en español. & Idiomas que el investigador puede evaluar con rigor.\\ \hline
IC4 & Relación directa con el problema (atención al cliente o venta conversacional; micro y pequeñas empresas) o con la solución (agentes conversacionales, recomendación conversacional, multimodalidad en comercio, RAG, personalización sin código). & Evita incluir trabajos que solo comparten palabras clave.\\ \hline
IC5 & Texto completo accesible y metadatos verificables (DOI o identificador persistente). & Permite extraer los datos de la comparación y verificar la referencia.\\ \hline
\multicolumn{3}{l}{\cellcolor{general}\textbf{Criterios de exclusión}}\\ \hline
EC1 & El tema se menciona solo de manera lateral. & Mantiene la relación directa exigida por IC4.\\ \hline
EC2 & Duplicado o versión no definitiva (preprint con versión publicada, resumen extendido, póster). & Se conserva la versión publicada.\\ \hline
EC3 & Información metodológica insuficiente (sin datos, método o métricas identificables), como actas de congresos, presentaciones de talleres o pósteres. & Impide la comparación con criterios comunes.\\ \hline
EC4 & Fuente no científica (blog, nota de prensa, informe comercial). & Se exige literatura revisada por pares.\\ \hline
EC5 & Dominio sin transferencia al comercio o a la atención al cliente (por ejemplo, salud, educación, banca o gestión interna), salvo que el componente estudiado sea directamente reutilizable. & Mantiene el foco en el problema de la tesis.\\ \hline
EC6 & Sin acceso al texto completo tras intentar la biblioteca, el repositorio y el autor. & Contraparte de IC5; se registra por transparencia.\\ \hline
\end{longtable}
\endgroup
\vspace{-6pt}
\notatab{IC = criterio de inclusión; EC = criterio de exclusión.}{Elaboración propia.}

%..............................................................................
```
### Depuración y selección de los estudios {#subsec:depuracion}

La selección se realizó en cinco etapas sucesivas: identificación, depuración, revisión de título y resumen, revisión del texto completo e inclusión. La razón de cada exclusión se registró con el código del criterio correspondiente, de modo que cada decisión puede verificarse. La Tabla~\ref{tab:depuracion} resume el número de registros en cada etapa.

```latex
\begin{table}[!htb]
\centering
\caption{Registros en cada etapa de la depuración}
\label{tab:depuracion}
\setstretch{1.0}\small
\setlength{\tabcolsep}{5pt}
\renewcommand{\arraystretch}{1.2}
\begin{tabular}{>{\raggedright\arraybackslash}p{2.8cm}>{\raggedright\arraybackslash}p{7.6cm}r}
\hline
\rowcolor{encabezado}
\textbf{Etapa} & \textbf{Detalle} & \textbf{N.º}\\
\hline
Identificación & Registros exportados de las cuatro bases de datos & 1\,828\\
 & Estudios identificados en una búsqueda exploratoria previa & 10\\
\hline
Depuración & Duplicados eliminados (mismo DOI o mismo título) & $-$367\\
\hline
Revisión de título y resumen & Registros revisados & 1\,471\\
 & Excluidos por EC1 (tema lateral) & $-$1\,051\\
 & Excluidos por EC5 (dominio sin transferencia) & $-$200\\
 & Excluidos por EC3 (información metodológica insuficiente) & $-$22\\
\hline
Revisión del texto completo & Estudios elegibles & 198\\
 & Seleccionados para la lectura del texto completo & 25\\
 & Excluidos por EC6 (sin acceso al texto completo) & $-$1\\
\hline
Inclusión & Estudios incluidos & 24\\
\hline
\end{tabular}
\notafig{EC = criterio de exclusión.}{Elaboración propia.}
\end{table}

```
#### Identificación y depuración

Las cuatro bases de datos aportaron 1\,828 registros exportados, a los que se sumaron 10 estudios identificados en una búsqueda exploratoria previa. Los registros se unificaron y se eliminaron los duplicados, identificados por coincidencia del DOI o, cuando este faltaba, del título normalizado; cuando un mismo estudio aparecía en varias bases, se conservó un solo registro. De este modo se eliminaron 367 duplicados, entre ellos dos estudios de la búsqueda exploratoria que también aparecieron en las búsquedas (Balachandran y Masum, 2025a; Fan et al., 2023), y quedaron 1\,471 registros únicos.

#### Revisión de título y resumen

Los 1\,471 registros se revisaron por título y, cuando este no permitía decidir, por su resumen. Se excluyeron 1\,273 registros. El motivo más frecuente fue EC1 (1\,051 registros): muchos estudios contienen los términos de búsqueda pero tratan otros problemas, como la recomendación de contenidos audiovisuales, la seguridad de los modelos de lenguaje o la adopción de inteligencia artificial en procesos internos. El segundo motivo fue EC5 (200 registros), que agrupa chatbots y asistentes aplicados a salud, educación, banca o gestión interna, cuyos requisitos difieren de los de la atención comercial. Por último, 22 registros se excluyeron por EC3, principalmente actas de congresos y presentaciones de talleres sin método identificable. Superaron esta etapa 198 estudios, distribuidos en las seis líneas de investigación.

#### Revisión del texto completo

Se seleccionaron para la lectura completa los estudios que cumplían dos condiciones: abordar al menos dos componentes de la propuesta (por ejemplo, conversación y comercio, multimodalidad y recuperación, o chatbots y micro o pequeñas empresas) y situarse en un contexto comercial o de pequeños negocios. Además, se procuró que cada una de las seis líneas de investigación quedara representada por al menos un estudio. Los demás estudios elegibles se conservan en el registro de depuración. Esta selección es una limitación de la revisión, como también lo es que la búsqueda no siguiera un protocolo formal de revisión sistemática como PRISMA 2020 (Page et al., 2021): los antecedentes reúnen la literatura más cercana a la propuesta, pero no todos los estudios elegibles.

De los 25 estudios seleccionados, uno se excluyó por EC6, porque su texto completo no estaba disponible en acceso abierto ni mediante el acceso institucional. Los 24 restantes se evaluaron con su texto completo, se les aplicaron nuevamente los criterios de inclusión y exclusión, y de cada uno se registraron los datos necesarios para la matriz de comparación. Todos cumplieron los criterios y se incluyeron en los antecedentes: seis de la línea L1, siete de L2, cuatro de L3, dos de L4, cuatro de L5 y uno de L6. Los 24 estudios se comparan en la matriz de la sección~\ref{subsec:matriz_comparacion} y se analizan en la síntesis de la sección~\ref{subsec:sintesis}.

```latex
%..............................................................................
```
### Matriz de comparación de trabajos relacionados {#subsec:matriz_comparacion}

Los 24 estudios incluidos se compararon mediante criterios comunes, adaptados de la matriz empleada en la revisión sistemática de Li et al. (2025) sobre aplicaciones de modelos multimodales de gran escala en dominios específicos. Esa matriz compara los estudios por dominio, modelo de lenguaje, modalidad, técnica de adaptación y disponibilidad del código. Se realizaron dos ajustes: el criterio ``modelo de lenguaje'' se generalizó a ``modelo o técnica principal'', para incluir estudios que no emplean modelos de lenguaje de gran escala, y se agregaron los criterios ``datos o muestra'' y ``resultados'', necesarios para comparar el contexto y el desempeño de cada estudio. En los estudios de adopción o de comportamiento del consumidor y en las revisiones de la literatura, que no proponen una solución técnica, los criterios que no corresponden se registran como ``No aplica''. La Tabla~\ref{tab:matriz_comparacion} presenta la comparación.

```latex
\begin{landscape}
\begingroup
\setstretch{1.0}\scriptsize
\setlength{\tabcolsep}{3pt}
\renewcommand{\arraystretch}{1.15}
\setlength{\extrarowheight}{1.5pt}
\begin{longtable}{>{\raggedright\arraybackslash}p{2.6cm}
                  >{\raggedright\arraybackslash}p{3.1cm}
                  >{\raggedright\arraybackslash}p{3.4cm}
                  >{\raggedright\arraybackslash}p{1.5cm}
                  >{\raggedright\arraybackslash}p{1.9cm}
                  >{\raggedright\arraybackslash}p{2.7cm}
                  >{\raggedright\arraybackslash}p{4.6cm}
                  >{\raggedright\arraybackslash}p{1.5cm}}
\caption{Matriz de comparación de trabajos relacionados}
\label{tab:matriz_comparacion}\\
\hline
\rowcolor{encabezado}
\textbf{Estudio} & \textbf{Dominio y contexto} & \textbf{Modelo o técnica principal} & \textbf{Modalidad} & \textbf{Adaptación} & \textbf{Datos / muestra} & \textbf{Resultados} & \textbf{Código}\\
\hline
\endfirsthead
\caption[]{Matriz de comparación de trabajos relacionados (continuación)}\\
\hline
\rowcolor{encabezado}
\textbf{Estudio} & \textbf{Dominio y contexto} & \textbf{Modelo o técnica principal} & \textbf{Modalidad} & \textbf{Adaptación} & \textbf{Datos / muestra} & \textbf{Resultados} & \textbf{Código}\\
\hline
\endhead
\hline
\endfoot
\multicolumn{8}{l}{\cellcolor{general}\textbf{L1. Recomendación conversacional multimodal}}\\*\noalign{\hrule height\arrayrulewidth}
Fan et al. (2023) \newline UaMC & Recomendación conversacional de películas. & Grafo de conocimiento multimodal (ResNet-50, Sentence-BERT) y DialoGPT. & Texto e imagen & Fine-tuning y \textit{prompts} & ReDial (10\,006 conv.) e INSPIRED. & Recall@50 = 0.452; supera a ChatGPT con LangChain (Recall@20: 0.254 frente a 0.015). & No reportado\\ \hline
Liu et al. (2023) \newline U-NEED & Preventa real en comercio electrónico chino (5 categorías). & Conjunto de datos y líneas base (BERT, GPT-2). & Texto & Fine-tuning & 7\,698 diálogos anotados. & F1 máx. = 0.798; el desempeño varía por categoría. & Sí\\ \hline
Wu (2024) \newline Tesis doctoral & Recomendación interactiva de moda con críticas del usuario. & POMDP y aprendizaje por refuerzo (4 modelos). & Texto e imagen & No aplica & Shoes y Fashion IQ; usuarios simulados. & Mejoras significativas; MMRAN +17--28\% al 5.º turno. & Sí\\ \hline
Guo et al. (2026) \newline VOGUE & Moda; diálogos reales comprador--asistente. & MLLM comerciales frente a asistentes humanos. & Texto e imagen & \textit{Zero-shot} & 60 diálogos; 36 artículos. & Correlación con el comprador: 0.636 (humanos) frente a 0.083 (GPT-5-mini). & Sí\\ \hline
Jeon et al. (2025) \newline LaViC & Belleza, moda y hogar. & LLaVA-v1.6 con imágenes condensadas. & Texto e imagen & Autodestilación y LoRA & 19\,000 conv. de Reddit. & HR@1 hasta +54.2\%; las imágenes sin tratar degradan el modelo. & Sí\\ \hline
Su et al. (2024) \newline SeMANTIC & Moda con pocos datos de entrenamiento. & Codificador del estado del diálogo. & Texto e imagen & Semisuper\-visado & MMD; 5\% anotado. & NDCG@5 = 75.87; supera a una base entrenada con todos los datos. & Sí\\ \hline
\multicolumn{8}{l}{\cellcolor{general}\textbf{L2. Visión por computador y multimodalidad en comercio electrónico}}\\*\noalign{\hrule height\arrayrulewidth}
Balachandran y Masum (2025a) \newline BiLens & Búsqueda por imagen en comercio electrónico de moda. & Florence-2, BERT y ViT con fusión temprana. & Texto e imagen & Sin adaptación & 1\,000 imágenes (Amazon); Myntra. & Precisión = 0.81; la fusión supera a los enfoques unimodales. & No reportado\\ \hline
Liu y She (2024) & Predicción de ventas con imágenes de producto. & ResNet-101, atención y BiLSTM. & Imagen y ventas & Supervisado & 6 conjuntos públicos. & MAE = 0.065; R\textsuperscript{2} y RMSE peores que algunas bases. & No reportado\\ \hline
Balachandran y Masum (2025b) \newline VisioRAG & Búsqueda visual en comercio electrónico. & ViT, Florence-2, Gemini con RAG y FAISS. & Texto e imagen & Fine-tuning (ViT) y RAG & 1\,000 imágenes (Amazon). & Precision@5 = 0.93 con RAG; Recall@5 baja de 0.23 a 0.17. & No reportado\\ \hline
Jadav (2025) & Búsqueda de productos e ingesta del catálogo. & BLIP, Sentence Transformers, Pinecone y OPT-350M. & Texto e imagen & RAG & 50 productos; 12 usuarios. & Top-1 = 86\%; latencia media de 1.9 s. & Sin enlace\\ \hline
Vy et al. (2025) & Búsqueda conversacional de moda (Vietnam). & Predictor de atributos y recuperador multimodal (Qwen2-VL, CLIP). & Texto e imagen & LoRA & Cerca de 1\,300 productos. & MRR = 0.663; éxito en cinco turnos o menos: 65\%. & Anunciado\\ \hline
Shirkhani et al. (2023) \newline Revisión & Recomendación de moda basada en imágenes. & Revisión narrativa. & Imagen y texto & No aplica & 144 referencias. & Brecha entre fotos de usuarios y de tiendas. & No aplica\\ \hline
De la Torre Ganoza y Reyes Herrera (2023) \newline Tesis & Reconocimiento de productos en \textit{retail} (Perú). & Revisión sistemática. & Imagen & No aplica & 20 artículos. & El reconocimiento depende del ángulo, la luz y el ruido. & No aplica\\ \hline
\multicolumn{8}{l}{\cellcolor{general}\textbf{L3. Asistentes conversacionales basados en RAG}}\\*\noalign{\hrule height\arrayrulewidth}
Yang et al. (2025) \newline RAGVA & Atención al cliente de Transurban (Australia). & LLM con RAG y filtros de seguridad. & Texto & RAG & Documentos; grupo focal de 9. & Guía en 3 pasos y 8 desafíos; sin métricas cuantitativas. & No\\ \hline
Xie et al. (2026) & Pequeñas empresas; tienda deportiva (Australia). & Plataforma RAG multiinquilino sin código. & Texto & RAG & 250 consultas y 250 ataques. & Detección de ataques de 1\% a 100\% (F1 = 99.8). & Sí\\ \hline
Huynh et al. (2025) & Restaurante (Vietnam). & LLaMA 3.2-1B con recuperación híbrida. & Texto & Fine-tuning y RAG & 8\,601 pares de pregunta y respuesta. & Fidelidad de 0.672 a 0.737; sin prueba con usuarios. & No reportado\\ \hline
Xie (2026) & Consumidores de Taobao (China). & Encuesta; SEM-ANN-NCA. & No aplica & No aplica & 360 usuarios. & Experiencia y personalización influyen en satisfacción y recompra. & No aplica\\ \hline
\multicolumn{8}{l}{\cellcolor{general}\textbf{L4. Adopción de chatbots e inteligencia artificial en micro y pequeñas empresas}}\\*\noalign{\hrule height\arrayrulewidth}
Lupiyoadi et al. (2025) & MIPYME y \textit{startups} (Indonesia). & UTAUT e inteligencia percibida; PLS-SEM. & No aplica & No aplica & 322 encuestados. & En MIPYME influyen desempeño, condiciones facilitadoras e inteligencia percibida. & No aplica\\ \hline
Rizomyliotis et al. (2022) & Pequeñas empresas familiares (Reino Unido). & Ecuaciones estructurales. & Texto & No aplica & 408 clientes. & R\textsuperscript{2} = 0.869 (experiencia) y 0.742 (satisfacción). & No aplica\\ \hline
\multicolumn{8}{l}{\cellcolor{general}\textbf{L5. Plataformas sin código para crear agentes conversacionales}}\\*\noalign{\hrule height\arrayrulewidth}
Salim et al. (2025) \newline QA Chatbot Builder & Chatbots de preguntas y respuestas. & Aplicación web: datos, fine-tuning, RAG y despliegue. & Texto & Fine-tuning y RAG & Ejemplo ilustrativo. & Sin evaluación cuantitativa. & Sí\\ \hline
Vu et al. (2026) & Plataforma híbrida de propósito general. & Árbol de decisión y LLM. & Texto & \textit{Prompts} & 44 autores; 30 usuarios. & SUS = 79.7; 92\% de tareas completadas. & No reportado\\ \hline
Quiles et al. (2026) \newline Bot-Craft & Chatbots orientados a tareas. & Bajo código con asistente GPT-4o-mini. & Texto & \textit{Prompts} & 7 participantes técnicos. & SUS = 83.57; exactitud del código de 75\% a 43\%. & Sí\\ \hline
Conrardy et al. (2026) & Personalización de agentes. & Canal de bajo código (BESSER). & Texto & \textit{Prompts} & 8 participantes. & SUS = 92.50 (técnicos) y 78.75 (no técnicos). & Sí\\ \hline
\multicolumn{8}{l}{\cellcolor{general}\textbf{L6. Comercio social y conversacional en pequeños negocios}}\\*\noalign{\hrule height\arrayrulewidth}
Malvin et al. (2022) & Microempresa de frutas por WhatsApp (Indonesia). & TF-IDF y SVM con respuestas fijas. & Texto & Supervisado & 640 mensajes reales. & Exactitud = 87.81\%; respuesta de 18.55 min a 0.8 s. & No reportado\\ \hline
\end{longtable}
\endgroup
\vspace{-6pt}
\notatab{HR@1 = tasa de acierto en la primera posición; LoRA = adaptación de bajo rango; MAE = error absoluto medio; MLLM = modelo multimodal de lenguaje de gran escala; MRR = rango recíproco medio; POMDP = proceso de decisión de Markov parcialmente observable; RAG = generación aumentada por recuperación; SUS = escala de usabilidad del sistema; SVM = máquina de vectores de soporte; ViT = Vision Transformer. Los valores se tomaron del texto completo de cada estudio; en BiLens se consignan los reportados en el resumen del artículo.}{Elaboración propia, con criterios adaptados de Li et al. (2025).}
\end{landscape}
```

Frente a estos estudios, la propuesta se sitúa en la preventa de microemprendimientos peruanos que venden por redes sociales. Combina un modelo de lenguaje con RAG sobre el catálogo del negocio, un componente de visión por computador para las imágenes que envían los compradores y un módulo de configuración sin código, sin ajuste fino de los modelos. A diferencia de los trabajos revisados, se evaluará con consultas reales de microemprendimientos de Lima, con microemprendedores como usuarios del módulo de configuración y con un panel de expertos, y medirá en un producto mínimo viable funcional el tiempo de respuesta, el costo por conversación, la proporción de consultas resueltas, la usabilidad y la validez del diseño.

```latex
%..............................................................................
```
### Síntesis crítica por líneas de investigación {#subsec:sintesis}

#### L1. Recomendación conversacional multimodal

Los estudios de esta línea coinciden en dos puntos: la preferencia del comprador se construye a lo largo de la conversación, y la información visual mejora la recomendación. Fan et al. (2023) lo muestran con UaMC, cuyo desempeño cae al eliminar las imágenes de su grafo de conocimiento y que supera ampliamente a ChatGPT conectado a una base local mediante LangChain; un modelo general, sin una recuperación y una representación adecuadas del catálogo, no basta para recomendar en un dominio específico. Wu (2024) formula el mismo problema como un proceso de decisión de Markov parcialmente observable, en el que el sistema solo conoce de forma incompleta lo que busca el usuario, y sus cuatro modelos de aprendizaje por refuerzo superan a las líneas base en conjuntos de moda.

Tres estudios recientes precisan en qué condiciones los modelos multimodales de gran escala pueden asumir esta tarea. Jeon et al. (2025) muestran que entregar las imágenes a un modelo de visión y lenguaje sin un tratamiento específico empeora la recomendación, y que condensarlas en pocos *embeddings* la mejora con claridad. Guo et al. (2026) encuentran que los modelos multimodales comerciales, usados sin adaptación, apenas reproducen las calificaciones que el comprador asigna a los productos (correlación de 0.083, frente a 0.636 de los asistentes humanos) y no generalizan la preferencia más allá de los artículos mencionados. Su et al. (2024), por su parte, obtienen buenos resultados anotando el estado del diálogo, es decir, los atributos que pidió el comprador, en solo el 5% de las conversaciones.

Estos resultados indican que un modelo multimodal general, usado tal cual, no basta para recomendar productos: necesita una representación explícita de lo que el comprador ha pedido y un tratamiento adecuado de las imágenes. Para una solución que no contempla entrenar modelos, ello orienta el diseño hacia el registro de las preferencias expresadas en la conversación y hacia la conversión de las imágenes en atributos o descripciones antes de consultar el catálogo.

Esta evidencia, sin embargo, proviene de condiciones distintas a las del comercio conversacional informal. UaMC usa conversaciones sobre películas y pósteres oficiales; los modelos de Wu (2024) se evalúan con usuarios simulados, cuyo realismo el propio autor señala como un desafío; y VOGUE y LaViC emplean conversaciones reales, pero con imágenes del catálogo de Amazon y no con las que envía el comprador. Liu et al. (2023) documentan esa distancia y construyen U-NEED con diálogos reales de preventa; su hallazgo principal es que los desafíos varían según la categoría de producto, pero el conjunto es solo textual y no permite estudiar las consultas con imagen.

#### L2. Visión por computador y multimodalidad en comercio electrónico

Balachandran y Masum (2025a) aportan la evidencia más directa a favor de combinar información visual y textual en la búsqueda de productos: BiLens describe con texto la imagen de consulta, fusiona esa descripción con los rasgos visuales y supera de forma significativa a los enfoques de una sola modalidad, con modelos preentrenados y sin ajuste, lo que conviene a una solución de bajo costo; su limitación es que solo usa imágenes de alta resolución. En VisioRAG, los mismos autores (Balachandran y Masum, 2025b) añaden RAG para refinar la descripción y elevan la precisión, aunque a costa de recuperar menos productos relevantes. Jadav (2025) aplica una idea similar a la incorporación automática del catálogo, pero con consultas solo textuales y un prototipo de 50 productos. Vy et al. (2025) llevan la multimodalidad a la conversación, pues el comprador parte de una imagen de referencia y la refina en varios turnos, aunque solo con ropa de mujer de una tienda y con parte de la retroalimentación generada de forma sintética. Ninguno de estos trabajos publica su código.

Todos estos trabajos usan imágenes de catálogo, y esa limitación importa. Shirkhani et al. (2023) señalan la amplia diferencia entre las fotografías que toman los usuarios y las imágenes profesionales de las tiendas, y De la Torre Ganoza y Reyes Herrera (2023) concluyen, en el contexto nacional, que el reconocimiento de productos depende del ángulo de la toma, del entrenamiento del modelo y de las condiciones de luz y ruido. Ambas observaciones describen bien las fotografías que intercambian compradores y microemprendedores. Liu y She (2024), por último, usan rasgos visuales para predecir ventas, pero su evidencia es débil: no describen el origen de los datos de ventas y su modelo es inferior a varias líneas base en R\textsuperscript{2} y RMSE, por lo que aquí se toma solo como indicio del valor de los rasgos visuales.

#### L3. Asistentes conversacionales basados en RAG

Yang et al. (2025) documentan el reemplazo de un asistente basado en reglas por uno basado en RAG en la empresa Transurban y proponen una guía de ingeniería con ocho desafíos. Tres de ellos se relacionan con esta propuesta: el manejo de datos multimodales, que resuelven convirtiendo las imágenes a texto; la actualización del sistema cuando cambian los modelos; y la falta de métricas de evaluación. El estudio no reporta métricas cuantitativas y se sitúa en una gran empresa con equipo de ingeniería propio.

Dos estudios llevan este tipo de asistente a pequeños negocios. Xie et al. (2026) presentan una plataforma de código abierto en la que pequeñas empresas despliegan, sin código, chatbots RAG sobre sus propios documentos, con equipos de bajo costo, datos aislados por negocio y defensas contra la inyección de instrucciones que detectaron todos los ataques de prueba. Huynh et al. (2025) desarrollan un chatbot para un restaurante con un modelo de lenguaje pequeño, ajustado y cuantizado para ejecutarse en equipos modestos sin una pérdida apreciable de fidelidad.

Ninguno de los dos evalúa el sistema con clientes reales ni procesa imágenes, y la solución de Huynh et al. (2025) exige ajustar el modelo para cada negocio, algo que un microemprendimiento no puede hacer por su cuenta. Xie et al. (2026) destacan además un requisito que los demás estudios no abordan: cuando un servicio atiende a varios negocios, debe proteger los datos de cada uno y los de sus clientes, lo que en el Perú se enmarca en la Ley N.º 29733, de Protección de Datos Personales (Congreso de la República del Perú, 2011).

Desde la perspectiva del comprador, Xie (2026) encuentra, con 360 usuarios del asistente de compras de Taobao, que la experiencia de uso y la personalización influyen en la satisfacción y en la intención de recompra. Esto justifica que la calidad de la interacción sea un criterio de diseño, aunque la evidencia proviene de una gran plataforma.

#### L4. Adopción de chatbots e inteligencia artificial en micro y pequeñas empresas

Lupiyoadi et al. (2025) extienden el modelo UTAUT con la inteligencia percibida y lo contrastan con MIPYMEs y *startups* de Indonesia. En las MIPYMEs, la intención de adoptar inteligencia artificial depende de la expectativa de desempeño, las condiciones facilitadoras y la inteligencia percibida, mientras que la expectativa de esfuerzo solo resulta significativa en las *startups*. El estudio mide la adopción de la inteligencia artificial en general, pero indica que en los negocios más pequeños pesa más contar con recursos y soporte que la facilidad de uso por sí sola.

Rizomyliotis et al. (2022) estudian a clientes de pequeñas empresas familiares del Reino Unido que atienden con chatbots textuales. La experiencia del cliente depende de factores funcionales (utilidad, resolución de problemas y personalización) y humanoides (presencia social, emociones y antropomorfismo) y determina su satisfacción, aunque ese efecto se atenúa en los clientes con un vínculo afectivo fuerte con el negocio. Para un microemprendimiento, esto sugiere que el agente debe resolver bien las consultas y adaptarse al trato del negocio, sin reemplazar por completo la atención del propietario. El estudio se limita a un solo país y a chatbots de solo texto.

#### L5. Plataformas sin código para crear agentes conversacionales

Los estudios de esta línea buscan que personas sin formación en programación puedan crear agentes conversacionales, y difieren en cuánto delegan en el modelo de lenguaje. Salim et al. (2025) integran en una aplicación web todo el ciclo de un chatbot de preguntas y respuestas, pero no evalúan su usabilidad ni los chatbots creados. Vu et al. (2026) combinan un árbol de decisión diseñado visualmente, que asegura pasos obligatorios como el consentimiento para el tratamiento de datos, con un modelo de lenguaje que atiende solo los turnos abiertos, y esta configuración híbrida completa más tareas que sus variantes puras. Quiles et al. (2026) generan la especificación del chatbot con un asistente basado en GPT-4o-mini, cuya exactitud cae a medida que las solicitudes se vuelven más largas, y Conrardy et al. (2026) generan automáticamente agentes adaptados al perfil de cada usuario final; los autores de este último advierten que sus participantes eran conocidos del supervisor del estudio.

Las plataformas revisadas superan el valor de referencia de 68 puntos en la escala SUS en todos los casos en que se midió, pero la línea presenta tres límites. Primero, la usabilidad se evaluó con muestras pequeñas y, en su mayoría, con participantes de formación técnica; cuando se distinguió entre perfiles, quienes no tenían formación técnica otorgaron puntuaciones menores (Conrardy et al., 2026). Segundo, cuanto más se delega en el modelo de lenguaje la construcción del agente, menos confiable es el resultado en las solicitudes complejas (Quiles et al., 2026), lo que favorece configuraciones acotadas, como las de Vu et al. (2026). Tercero, todas las plataformas son textuales y de propósito general: ninguna incorpora el catálogo de un negocio ni el análisis de imágenes, que son centrales en la venta por redes sociales. La única que se dirige expresamente a pequeños negocios, la de Xie et al. (2026), comparte esta última limitación.

#### L6. Comercio social y conversacional en pequeños negocios

Malvin et al. (2022) presentan el único estudio revisado que se sitúa en una microempresa que vende por mensajería: un negocio de frutas de Indonesia, atendido por su dueña, cuyo chatbot de WhatsApp clasifica cada mensaje en una de ocho intenciones y responde con textos predefinidos. El estudio confirma que la demora en responder es un problema concreto de este tipo de venta y que buena parte de las consultas son preguntas recurrentes. Sus límites son los de los chatbots anteriores a los modelos de lenguaje de gran escala: el sistema solo entiende las palabras de sus datos de entrenamiento, falla ante abreviaturas, errores de tipeo o preguntas con varias intenciones, no procesa imágenes y obliga a cada negocio a etiquetar sus mensajes y redactar sus respuestas; además, su evaluación con usuarios no informa el tamaño de la muestra. La recuperación sobre el catálogo, el análisis de imágenes y la configuración sin código que propone esta investigación apuntan a estos límites.

```latex
%..............................................................................
```
### Brecha de investigación {#subsec:brecha}

La comparación de los estudios revisados permite identificar la brecha que la propuesta busca cubrir. La Tabla~\ref{tab:brechas} la descompone según su tipo.

```latex
\begingroup
\setstretch{1.0}\small
\setlength{\tabcolsep}{4pt}
\renewcommand{\arraystretch}{1.15}
\begin{longtable}{>{\raggedright\arraybackslash}p{2.3cm}
                  >{\raggedright\arraybackslash}p{6.3cm}
                  >{\raggedright\arraybackslash}p{5.0cm}}
\caption{Tipos de brecha identificados en los estudios revisados}
\label{tab:brechas}\\
\hline
\rowcolor{encabezado}
\textbf{Tipo} & \textbf{Evidencia} & \textbf{Cómo la aborda la propuesta}\\
\hline
\endfirsthead
\caption[]{Tipos de brecha identificados (continuación)}\\
\hline
\rowcolor{encabezado}
\textbf{Tipo} & \textbf{Evidencia} & \textbf{Cómo la aborda la propuesta}\\
\hline
\endhead
\hline
\endfoot
Teórica &
Los modelos de adopción explican la intención del negocio de adoptar inteligencia artificial en general (Lupiyoadi et al., 2025), y los de experiencia del cliente explican su satisfacción con el chatbot (Rizomyliotis et al., 2022; Xie, 2026); sin embargo, ambas perspectivas se han estudiado por separado, y ningún estudio revisado las vincula con las características de diseño de una herramienta sin código para microemprendimientos. &
Traduce los factores de ambas perspectivas en requisitos e indicadores del diseño: las condiciones facilitadoras, como la guía y el soporte dentro de la herramienta, y la facilidad de configuración, por el lado del negocio, y la resolución de consultas y la personalización, por el lado del cliente.\\ \hline
Tecnológica &
Los estudios multimodales no son conversacionales (BiLens, VisioRAG, Jadav) o no analizan imágenes enviadas por el comprador (UaMC, Wu, LaViC, VOGUE, Vy et al.); el estudio con diálogos reales de preventa es solo textual (U-NEED); tanto los asistentes RAG para pequeños negocios (Xie et al., 2026; Huynh et al., 2025) como las plataformas sin código (L5) son solo textuales; y el único chatbot estudiado en una microempresa que vende por WhatsApp clasifica intenciones con respuestas predefinidas (Malvin et al., 2022). &
Integra en un solo diseño, configurable sin código, la recuperación sobre el catálogo del negocio y el análisis de las imágenes que el cliente envía durante la conversación.\\ \hline
Contextual &
La evidencia proviene de grandes plataformas o empresas de China, Australia e Indonesia; del comercio electrónico de Amazon, Myntra, Reddit y Tiki; y de pequeños negocios del Reino Unido, Australia, Vietnam e Indonesia. El único estudio en una microempresa que vende por mensajería es de Indonesia y es anterior a los modelos de lenguaje de gran escala (Malvin et al., 2022); ninguno se sitúa en microemprendimientos latinoamericanos que venden por redes sociales. &
Toma como población a microemprendimientos peruanos que venden por redes sociales y mensajería.\\ \hline
Empírica &
Las imágenes evaluadas son de alta calidad o de catálogo (BiLens, VisioRAG, UaMC, Wu, LaViC, Vy et al.), aunque las fotografías cotidianas difieren de ellas (Shirkhani et al., 2023; De la Torre Ganoza y Reyes Herrera, 2023). Además, los modelos multimodales generales, sin un tratamiento específico, no infieren adecuadamente la preferencia del comprador (Guo et al., 2026; Jeon et al., 2025). &
Construye los escenarios de calidad con consultas reales de microemprendimientos, incluidas las fotografías que envían los compradores, y convierte las imágenes en atributos antes de consultar el catálogo.\\ \hline
Metodológica &
Evaluación sobre conjuntos de referencia, con usuarios simulados o con grupos focales, sin métricas de operación; menos de la mitad de los 19 estudios que proponen o evalúan una solución técnica publica su código (nueve), y ninguno de la línea L2; la usabilidad de las plataformas sin código se midió con muestras de 7 a 44 participantes, en su mayoría con formación técnica (Conrardy et al., 2026; Quiles et al., 2026); y algunos resultados no respaldan del todo la superioridad declarada (Liu y She, 2024; Balachandran y Masum, 2025b). &
Define de antemano indicadores, fórmulas y criterios de validación (Tabla~\ref{tab:operacionalizacion}), mide en un PMV funcional el tiempo de respuesta, la capacidad y el costo por conversación, y evalúa la usabilidad del panel de configuración con microemprendedores, que son sus usuarios reales.\\ \hline
\end{longtable}
\endgroup
\vspace{-6pt}
\notatab{Las brechas se clasifican en teóricas, metodológicas, empíricas, tecnológicas y contextuales.}{Elaboración propia.}
\vspace{8pt}
```

En síntesis, la literatura muestra que combinar información visual y textual mejora la búsqueda y la recomendación de productos, que los asistentes basados en RAG pueden ofrecerse a pequeños negocios con recursos limitados y que las plataformas sin código permiten crear agentes con una usabilidad aceptable. Estos resultados, sin embargo, se obtienen por separado, con imágenes de catálogo y en contextos distintos al de los microemprendimientos que venden por redes sociales, donde la única experiencia documentada emplea respuestas fijas (Malvin et al., 2022). Esta investigación diseñará una plataforma que integra la recuperación sobre el catálogo del negocio, el análisis de las imágenes que envían los compradores y una configuración sin código, la implementará en un PMV funcional y la evaluará con consultas reales de microemprendimientos peruanos.

```latex
%==============================================================================
%  CAPITULO II
%==============================================================================
```
# Marcos teórico y conceptual

Este capítulo presenta los conocimientos en los que se apoya la investigación. El marco teórico cubre tanto el dominio del problema como las técnicas con las que se propone resolverlo, y se organiza en siete temas: el comercio conversacional y la adopción tecnológica en microempresas; los sistemas de recomendación conversacional; el procesamiento del lenguaje natural y los modelos de lenguaje de gran escala; la generación aumentada por recuperación; la visión por computador; los modelos multimodales de visión y lenguaje; y los agentes conversacionales basados en inteligencia artificial generativa. Después se definen los principales conceptos empleados y se expone el marco metodológico.

```latex
%------------------------------------------------------------------------------
```
## Marco teórico

### El dominio del problema: comercio conversacional y microempresas

#### Microempresas y comercio electrónico conversacional

En el Perú, una microempresa se define principalmente por su nivel de ventas anuales, que no debe superar las 150 unidades impositivas tributarias (Congreso de la República del Perú, 2013). Junto con las pequeñas y medianas empresas, las microempresas representan la gran mayoría de las unidades formales y concentran buena parte del empleo privado (Ministerio de la Producción, 2025). Tienen recursos humanos y financieros limitados, dependen mucho del propietario en la operación diaria y sus procesos están poco digitalizados (Business Empresarial, 2025; Malvin et al., 2022), rasgos que condicionan el tipo de tecnología que pueden adoptar (Lupiyoadi et al., 2025).

El comercio electrónico (e-commerce) es la compraventa de bienes y servicios a través de medios digitales (Laudon y Traver, 2021). En su forma clásica se apoya en una tienda virtual con catálogo y carrito de compra, en la que el cliente navega, selecciona y paga por su cuenta. El comercio conversacional (conversational commerce o c-commerce), en cambio, construye la venta dentro de una conversación en aplicaciones de mensajería, con frecuencia mediada por chatbots (Sidlauskiene et al., 2023). Cuando la actividad comercial se apoya en las redes sociales se habla además de comercio social (social commerce) (Liang y Turban, 2011). En el comercio conversacional, el cliente pregunta, negocia, solicita imágenes adicionales y confirma su pedido mediante mensajes en lenguaje natural, y lo que desea se va precisando a lo largo del diálogo. En el Perú, la mayor parte del comercio digital de los pequeños emprendedores ocurre bajo esta modalidad y no en tiendas virtuales propias (Cámara Peruana de Comercio Electrónico, 2025). Esta forma de operar define los requisitos de cualquier solución que pretenda asistir a los microemprendimientos.

#### Adopción tecnológica: el modelo UTAUT

La adopción de una tecnología depende de su capacidad técnica y también de cómo la perciben sus usuarios potenciales. El marco más consolidado para explicarla es la teoría unificada de aceptación y uso de la tecnología (UTAUT), formulada por Venkatesh et al. (2003) a partir de la integración de ocho modelos previos. La UTAUT identifica cuatro constructos que determinan la intención de uso y el uso efectivo de una tecnología: la expectativa de desempeño, entendida como el grado en que el usuario cree que la herramienta mejorará su rendimiento; la expectativa de esfuerzo, es decir, la facilidad de uso percibida; la influencia social, que se refiere a la presión del entorno para utilizarla; y las condiciones facilitadoras, esto es, la disponibilidad de recursos y de soporte para emplearla. El modelo incorpora además variables moderadoras como la edad, el género y la experiencia (véase la Figura~\ref{fig:utaut}).

```latex
\begin{figure}[htbp]
\centering
\caption{Modelo de la teoría unificada de aceptación y uso de la tecnología (UTAUT)}
\label{fig:utaut}
\includegraphics[width=0.85\textwidth]{figuras/utaut.jpg}
\notafig{El modelo integra cuatro constructos determinantes de la intención de uso y del uso efectivo de la tecnología, moderados por el género, la edad, la experiencia y la voluntariedad de uso.}{Elaboración propia, adaptada de Venkatesh et al. (2003).}
\end{figure}
```

Diversas extensiones recientes han adaptado la UTAUT al contexto de la inteligencia artificial en micro, pequeñas y medianas empresas, e incorporan constructos como la *inteligencia percibida*. En las MIPYMEs, la intención de adoptar inteligencia artificial depende de la expectativa de desempeño, de la inteligencia percibida y de las condiciones facilitadoras, que influyen además en el uso efectivo; la expectativa de esfuerzo, en cambio, solo resulta significativa en las startups (Lupiyoadi et al., 2025). Este hallazgo se complementa con modelos que describen el ciclo posterior a la adopción, como el modelo de gestión de motivación y expectativas, que conecta la calidad de la interacción inicial con la confirmación de expectativas, la satisfacción y la recompra del cliente (Xie, 2026). Este marco justifica que la plataforma propuesta combine una configuración simple con guía y soporte para el microemprendedor.

### Sistemas de recomendación conversacional

#### De los sistemas de recomendación tradicionales a los conversacionales

Un sistema de recomendación es un programa que sugiere ítems relevantes a un usuario a partir de información sobre sus preferencias (Ricci et al., 2022). Las técnicas clásicas suelen agruparse en tres familias: el *filtrado basado en contenido*, que recomienda ítems similares a los que el usuario valoró de forma positiva según sus atributos; el *filtrado colaborativo*, que aprovecha el comportamiento de usuarios con gustos afines; y los *enfoques híbridos*, que combinan los dos anteriores. Estos sistemas operan de manera estática, ya que infieren la preferencia a partir del historial acumulado y entregan una lista de recomendaciones en un solo paso, sin interactuar con el usuario durante el proceso (Gao et al., 2021).

Un sistema de recomendación conversacional (CRS, por sus siglas en inglés) supera esa limitación, pues obtiene y refina las preferencias mediante un diálogo de múltiples turnos. Según la revisión de Gao et al. (2021), un CRS se caracteriza por interactuar en lenguaje natural, elicitar de forma explícita o implícita las preferencias del usuario y ejecutar acciones, ya sea preguntar o recomendar, sobre la base de la información acumulada en cada momento. Al dialogar, el sistema reduce la asimetría de información propia de la búsqueda: puede aclarar dudas, proponer alternativas y corregir el rumbo según la respuesta del usuario, mientras que un recomendador estático tiene un solo intento.

#### Elicitación dinámica de preferencias e interacción multiturno

El rasgo distintivo de un CRS es la elicitación dinámica de preferencias a través de interacciones de múltiples turnos y de ciclo cerrado: el sistema recomienda, observa la realimentación del usuario y ajusta su siguiente acción, repitiendo el ciclo hasta satisfacer la necesidad (Gao et al., 2021; véase la Figura~\ref{fig:crs}). Una dificultad central es la observabilidad parcial, pues en cada turno el sistema dispone solo de un retrato incompleto de lo que el usuario desea, y esa preferencia puede variar con cada mensaje (Fan et al., 2023). Además, la realimentación adopta formas diversas, que van desde valoraciones explícitas hasta críticas en lenguaje natural sobre un ítem mostrado, lo que obliga al sistema a interpretar enunciados ambiguos y cargados de contexto (Wu, 2024).

```latex
\begin{figure}[htbp]
\centering
\caption{Ciclo de interacción de un sistema de recomendación conversacional}
\label{fig:crs}
\includegraphics[width=0.9\textwidth]{figuras/crs.jpg}
\notafig{El sistema alterna entre preguntar por atributos y recomendar ítems, y actualiza su estimación de la preferencia del usuario en cada turno.}{Elaboración propia, adaptada de Gao et al. (2021).}
\end{figure}
```

El uso de datos reales de preventa ha permitido caracterizar estas dificultades con mayor precisión. El conjunto U-NEED, construido a partir de diálogos reales entre clientes y vendedores, evidenció que tareas como la comprensión del diálogo, la elicitación de necesidades y la recomendación presentan desafíos distintos según la categoría de producto, lo que refuerza la necesidad de adaptar el sistema a cada dominio (Liu et al., 2023).

#### Formalización como proceso de decisión y arquitectura por módulos

Para manejar la incertidumbre derivada de la observabilidad parcial, la investigación reciente formaliza la recomendación conversacional como un *proceso de decisión de Markov parcialmente observable* (POMDP), en el que el sistema debe elegir, en cada turno, la acción que maximiza la probabilidad de satisfacer al usuario a partir de un estado que solo conoce de forma incompleta (Wu, 2024). Sobre esta base, el razonamiento del sistema suele descomponerse en módulos: un *estimador*, que infiere la preferencia del usuario a partir de las señales recibidas; un *generador*, que contrasta esa estimación con el inventario para ordenar las recomendaciones; y un *evaluador*, que juzga la calidad de la estimación a la luz del historial. Esta descomposición, abordada con técnicas de aprendizaje por refuerzo y aprendizaje multimodal (Wu, 2024), describe en términos técnicos lo que el microemprendedor hace de manera intuitiva al atender a sus clientes.

### Procesamiento del lenguaje natural y modelos de lenguaje de gran escala

#### La arquitectura Transformer y el mecanismo de atención

El procesamiento del lenguaje natural (PLN) es la rama de la inteligencia artificial que estudia la interacción entre las máquinas y el lenguaje humano (Jurafsky y Martin, 2026). Su avance más influyente de la última década fue la arquitectura Transformer, introducida por Vaswani et al. (2017). A diferencia de las redes recurrentes, que procesan el texto de forma secuencial, el Transformer se apoya en el mecanismo de autoatención (self-attention), que pondera la relevancia de cada elemento de la secuencia respecto de todos los demás. De manera intuitiva, para cada palabra el modelo calcula tres representaciones, denominadas consulta, clave y valor, y, mediante su comparación, determina a qué otras palabras debe prestar atención para construir una representación contextual. Este diseño permite capturar dependencias de largo alcance y, al prescindir de la recurrencia, paralelizar el cómputo y entrenar el modelo sobre volúmenes de texto mucho mayores (Vaswani et al., 2017; véase la Figura~\ref{fig:transformer}).

```latex
\begin{figure}[htbp]
\centering
\caption{Arquitectura Transformer de codificador y decodificador}
\label{fig:transformer}
\includegraphics[width=0.6\textwidth]{figuras/transformer.jpg}
\notafig{La arquitectura combina bloques de atención multicabeza y redes feed-forward, tanto en el codificador como en el decodificador.}{Elaboración propia, adaptada de Vaswani et al. (2017).}
\end{figure}

```
#### Representación del texto: tokens y embeddings

Para que un modelo procese texto, este se divide primero en unidades llamadas *tokens*, que pueden ser palabras o fragmentos de palabras, y luego cada token se transforma en un vector numérico denominado *embedding*. Estos vectores ubican las unidades de lenguaje en un espacio de alta dimensión, en el que la proximidad refleja la similitud semántica (Jurafsky y Martin, 2026). Los *embeddings contextuales* mejoraron este esquema: en ellos, la representación de una palabra depende de la oración en la que aparece. El modelo BERT, basado en Transformers bidireccionales, popularizó este enfoque y mejoró de forma notable el desempeño en numerosas tareas de comprensión del lenguaje (Devlin et al., 2019). La calidad de los embeddings influye tanto en los modelos generativos como en la recuperación de información que se describe más adelante.

#### Preentrenamiento, ajuste fino y aprendizaje en contexto

Los modelos de lenguaje de gran escala (LLM) se construyen en dos etapas. En primer lugar, se realiza un preentrenamiento autosupervisado sobre grandes corpus de texto, en el que el modelo aprende a predecir las palabras siguientes y, con ello, una representación general del lenguaje. En segundo lugar, y de manera opcional, se aplica un ajuste fino (fine-tuning) sobre datos específicos de una tarea (Devlin et al., 2019). Brown et al. (2020) mostraron que, al aumentar la escala del modelo y de los datos, surgen capacidades de aprendizaje en contexto (in-context learning), de modo que el modelo resuelve tareas nuevas a partir de unos pocos ejemplos incluidos en la instrucción (prompt), sin necesidad de reentrenarse. Esta propiedad sustenta la práctica de la ingeniería de instrucciones (prompt engineering) y es la que permite especializar el comportamiento de un agente conversacional simplemente ajustando su instrucción y el contexto que se le proporciona (Brown et al., 2020).

#### Capacidades y limitaciones de los modelos de lenguaje

Los LLM tienen una notable fluidez y capacidad de generalización, pero también limitaciones bien documentadas (Gao et al., 2023). Su conocimiento queda fijado en el momento del entrenamiento, por lo que ignoran información posterior o propia de un dominio cerrado; pueden producir respuestas plausibles pero falsas, fenómeno conocido como alucinación; y su razonamiento no es trazable, de modo que resulta difícil verificar de dónde proviene una afirmación. Para un agente de ventas, estas limitaciones son críticas, porque el catálogo, los precios y las políticas de un negocio cambian con frecuencia y no forman parte del conocimiento paramétrico del modelo. La generación aumentada por recuperación, que se describe a continuación, aborda este problema.

### Generación aumentada por recuperación (RAG)

#### Fundamento y arquitectura general

La generación aumentada por recuperación (RAG), propuesta por Lewis et al. (2020), combina el conocimiento paramétrico de un modelo generativo con el conocimiento no paramétrico contenido en una base de datos externa. El sistema recupera fragmentos de información relevantes para la consulta y los entrega al modelo como contexto, de modo que la respuesta queda fundamentada en datos verificables y actualizables, sin depender solo de lo memorizado durante el entrenamiento ni reentrenar el modelo. Una arquitectura RAG tiene dos componentes: un recuperador (retriever), que localiza la información pertinente, y un generador (generator), por lo general un LLM, que redacta la respuesta a partir de esa información (Gao et al., 2023).

#### Representación vectorial y búsqueda por similitud

El recuperador moderno opera sobre representaciones vectoriales. La base de conocimiento, que puede incluir catálogos, descripciones y políticas, se divide en fragmentos (chunks); cada fragmento se transforma en un embedding y se almacena en una base de datos vectorial. Cuando llega una consulta, esta también se convierte en un embedding, y el sistema busca los fragmentos cuyos vectores son más cercanos, con medidas como la similitud del coseno y algoritmos de búsqueda de vecinos más cercanos aproximados (ANN), que recuperan de forma eficiente los $k$ fragmentos más relevantes entre millones de candidatos. Como esta recuperación densa se basa en el significado y no en la coincidencia exacta de palabras, permite responder con precisión a preguntas formuladas de maneras muy diversas (Gao et al., 2023).

#### El flujo de un sistema RAG

El funcionamiento de un sistema RAG se organiza en cuatro etapas (véase la Figura~\ref{fig:rag}). En la indexación, la base de conocimiento se fragmenta, se convierte en embeddings y se almacena en la base vectorial. En la recuperación, la consulta del usuario se vectoriza y se obtienen los fragmentos más similares. En la aumentación, esos fragmentos se insertan, junto con la consulta, en la instrucción que recibirá el modelo. Por último, en la generación, el LLM redacta una respuesta fundamentada en el contexto recuperado. Este flujo permite que un agente conversacional responda con base en el catálogo, los precios y las políticas específicas de cada negocio, sin que esa información tenga que estar incorporada en los parámetros del modelo (Gao et al., 2023; Lewis et al., 2020).

```latex
\begin{figure}[htbp]
\centering
\caption{Flujo general de un sistema de generación aumentada por recuperación (RAG)}
\label{fig:rag}
\includegraphics[width=0.9\textwidth]{figuras/rag.jpg}
\notafig{El flujo comprende la indexación de la base de conocimiento, la recuperación de fragmentos relevantes, su incorporación al prompt y la generación de la respuesta.}{Elaboración propia, adaptada de Gao et al. (2023).}
\end{figure}

```
#### Paradigmas y evaluación

La literatura distingue una progresión de paradigmas (Gao et al., 2023). El *Naive RAG* aplica el flujo básico de recuperar y generar. El *Advanced RAG* incorpora optimizaciones antes de la recuperación, como la reescritura de la consulta, y después de ella, como el reordenamiento o re-ranking de los fragmentos recuperados, con el fin de elevar la precisión del contexto. El *Modular RAG* reorganiza estos elementos en módulos intercambiables que dan lugar a arquitecturas más flexibles. La evaluación de estos sistemas suele atender a tres dimensiones: la *fidelidad*, es decir, que la respuesta se ajuste al contexto recuperado; la *relevancia de la respuesta*, esto es, que conteste lo que se preguntó; y la *relevancia del contexto*, que se refiere a que se recupere lo pertinente. En un entorno productivo, un asistente basado en RAG reemplazó a uno basado en reglas y amplió de forma notable el rango de situaciones que podían atenderse (Yang et al., 2025).

### Visión por computador y representación de imágenes

#### Tareas de la visión por computador

La visión por computador es el campo que dota a las máquinas de la capacidad de extraer información a partir de imágenes. Entre sus tareas fundamentales se encuentran la clasificación, que consiste en asignar una etiqueta a una imagen; la detección de objetos, que localiza y clasifica los elementos dentro de la imagen; la segmentación, que delimita regiones; y la recuperación de imágenes por contenido, que busca imágenes similares a una de consulta (Szeliski, 2022). En el comercio electrónico, estas tareas permiten extraer de forma automática atributos como el color, la forma y la textura de un producto, información que puede emplearse tanto para recomendar como para anticipar la demanda (Liu y She, 2024).

#### Redes neuronales convolucionales y arquitecturas residuales

Durante la última década, la herramienta dominante en visión por computador han sido las redes neuronales convolucionales (CNN). Estas redes aplican filtros, denominados convoluciones, que detectan patrones locales como bordes, texturas y formas, y los combinan, capa a capa, en representaciones cada vez más abstractas; por su parte, las operaciones de submuestreo (pooling) reducen la dimensión y aportan cierta invarianza a la posición (LeCun et al., 2015). Al aumentar la profundidad de estas redes aparece el problema de la degradación del entrenamiento, que He et al. (2016) resolvieron con las redes residuales (ResNet), mediante conexiones de salto (skip connections) que facilitan el flujo del gradiente y permiten entrenar redes muy profundas. Variantes como ResNet-101 se emplean habitualmente como extractores de características visuales en aplicaciones de comercio electrónico (Liu y She, 2024).

#### Vision Transformers

Una evolución reciente es el Vision Transformer (ViT), propuesto por Dosovitskiy et al. (2021), que adapta la arquitectura Transformer al dominio visual. En lugar de aplicar convoluciones, el ViT divide la imagen en fragmentos (patches) de tamaño fijo, los trata como una secuencia de tokens, de manera análoga a las palabras de una oración, y les aplica el mecanismo de autoatención (véase la Figura~\ref{fig:vit}). Este enfoque alcanza o supera el desempeño de las CNN cuando se dispone de suficientes datos de entrenamiento, y facilita la integración con los modelos de lenguaje porque comparte con ellos el procesamiento basado en atención (Dosovitskiy et al., 2021).

```latex
\begin{figure}[htbp]
\centering
\caption{Extracción de características visuales: red convolucional frente a Vision Transformer}
\label{fig:vit}
\includegraphics[width=0.95\textwidth]{figuras/cnn_vit.jpg}
\notafig{La red convolucional extrae características mediante bloques residuales, mientras que el Vision Transformer divide la imagen en parches y aplica autoatención sobre la secuencia resultante.}{Elaboración propia, adaptada de He et al. (2016) y Dosovitskiy et al. (2021).}
\end{figure}

```
### Modelos multimodales de visión y lenguaje

#### Modelos de visión-lenguaje y modelos multimodales de gran escala

La *multimodalidad* designa la capacidad de un sistema para procesar de manera conjunta información de distinta naturaleza, como el texto y las imágenes (Baltrušaitis et al., 2019). Un antecedente importante es el modelo CLIP, que, mediante *aprendizaje contrastivo*, aprende un espacio de representación común para imágenes y textos a partir de grandes cantidades de pares imagen--descripción, de modo que una imagen y su descripción quedan próximas en dicho espacio (Radford et al., 2021). Sobre esta base se han desarrollado los *modelos de visión-lenguaje* (VLM) y los *modelos multimodales de gran escala* (MLLM), que por lo general combinan un codificador visual, un módulo de proyección que alinea las representaciones visuales con el espacio del lenguaje y un LLM que razona sobre ambas modalidades (Yin et al., 2024). Yin et al. (2024) revisan las arquitecturas y las estrategias de alineamiento de los MLLM, y Lin (2025) documenta la rápida expansión de este campo a partir del análisis de cerca de 26\,000 publicaciones.

#### Estrategias de fusión multimodal

Una decisión de diseño importante es cómo combinar las modalidades. En la *fusión temprana* (early fusion), las representaciones visual y textual se integran antes de la inferencia y se procesan de manera conjunta; en la *fusión tardía* (late fusion), cada modalidad se procesa por separado y sus resultados se combinan al final; y los esquemas *híbridos* combinan ambos enfoques (Baltrušaitis et al., 2019). En los modelos multimodales de gran escala es frecuente, además, una *fusión intermedia*, en la que las representaciones de cada modalidad se integran dentro del modelo, por ejemplo mediante capas de atención cruzada (Yin et al., 2024). La Figura~\ref{fig:fusion} contrasta la fusión temprana, la intermedia y la tardía. Una fusión adecuada de las representaciones visuales y textuales supera de forma estadísticamente significativa a los enfoques unimodales en la recomendación de productos de comercio electrónico (Balachandran y Masum, 2025a), lo que fundamenta la elección de un enfoque multimodal para el componente de análisis de imágenes de la plataforma.

```latex
\begin{figure}[htbp]
\centering
\caption{Estrategias de fusión de representaciones visuales y textuales}
\label{fig:fusion}
\includegraphics[width=0.95\textwidth]{figuras/fusion.jpg}
\notafig{Se contrastan la fusión temprana, la fusión intermedia basada en mecanismos de atención y la fusión tardía por combinación de predicciones.}{Elaboración propia, adaptada de Baltrušaitis et al. (2019) y Yin et al. (2024).}
\end{figure}

```
#### Aplicaciones: descripción de imágenes y recomendación multimodal

Dos aplicaciones de estos modelos son útiles para el problema estudiado. La descripción de imágenes (image captioning) genera texto que describe el contenido de una imagen, y la respuesta visual a preguntas permite consultar sobre ella en lenguaje natural (Baltrušaitis et al., 2019). En el marco propuesto por Balachandran y Masum (2025a), por ejemplo, un modelo de lenguaje genera descripciones a partir de la imagen de consulta y un Vision Transformer extrae sus características visuales; ambas representaciones se fusionan para recuperar productos relevantes. Con este enfoque, la imagen que un cliente envía durante la conversación puede usarse como consulta sobre el catálogo del negocio.

### Agentes conversacionales basados en inteligencia artificial generativa

Un agente conversacional o chatbot es un sistema que sostiene un diálogo con el usuario en lenguaje natural (Adamopoulou y Moussiades, 2020). En sus inicios, estos sistemas se construyeron sobre reglas y flujos predefinidos, es decir, árboles de decisión que guían la conversación por rutas fijas; aunque resultan predecibles, fallan ante consultas imprevistas o que se salen del guion (Adamopoulou y Moussiades, 2020; Vu et al., 2026). Los agentes basados en modelos de lenguaje generativos superan esa rigidez, pues producen respuestas flexibles y contextualmente relevantes, y cuando se combinan con recuperación (RAG) pueden fundamentar esas respuestas en información específica y actualizada del negocio (Yang et al., 2025). En su forma más avanzada, un agente puede orquestar varias capacidades dentro de una misma conversación, como consultar el catálogo, interpretar una imagen o recomendar un producto (Jeon et al., 2025; Vy et al., 2025). Aplicado a la venta, este tipo de agente actúa, en la práctica, como un sistema de recomendación conversacional que atiende la etapa de preventa, y su diseño debe cuidar la calidad de la interacción, de la que dependen la satisfacción y la fidelización del cliente (Xie, 2026).

```latex
%------------------------------------------------------------------------------
```
## Marco conceptual

A continuación se definen los principales conceptos, en el sentido con que se usan en esta investigación.

```latex
\begin{enumerate}[label=\alph*),leftmargin=1.2cm,itemsep=3pt]
\item \textbf{Microempresa:} unidad empresarial cuyas ventas anuales no superan las 150 unidades impositivas tributarias (Congreso de la República del Perú, 2013).
\item \textbf{Comercio electrónico (e-commerce):} compraventa de bienes y servicios a través de medios digitales (Laudon y Traver, 2021).
\item \textbf{Comercio conversacional (c-commerce):} modalidad de comercio digital en la que la venta se construye dentro de una conversación en aplicaciones de mensajería (Sidlauskiene et al., 2023); cuando se apoya en redes sociales se habla de comercio social (Liang y Turban, 2011).
\item \textbf{UTAUT:} teoría que explica la intención de uso y el uso efectivo de una tecnología mediante la expectativa de desempeño, la expectativa de esfuerzo, la influencia social y las condiciones facilitadoras (Venkatesh et al., 2003).
\item \textbf{Sistema de recomendación:} programa que sugiere ítems relevantes a un usuario a partir de sus preferencias (Ricci et al., 2022).
\item \textbf{Sistema de recomendación conversacional (CRS):} sistema que obtiene y refina las preferencias del usuario mediante un diálogo de múltiples turnos en lenguaje natural (Gao et al., 2021).
\item \textbf{Elicitación dinámica de preferencias:} ciclo en el que el sistema recomienda, observa la realimentación del usuario y ajusta su siguiente acción (Wu, 2024).
\item \textbf{POMDP:} proceso de decisión de Markov parcialmente observable; formaliza la recomendación conversacional cuando el sistema solo conoce de forma incompleta lo que busca el usuario (Wu, 2024).
\item \textbf{Procesamiento del lenguaje natural (PLN):} rama de la inteligencia artificial que estudia la interacción entre las máquinas y el lenguaje humano (Jurafsky y Martin, 2026).
\item \textbf{Transformer:} arquitectura basada en autoatención que pondera la relevancia de cada elemento de una secuencia respecto de los demás (Vaswani et al., 2017).
\item \textbf{Token y embedding:} el token es la unidad en que se divide el texto, y el embedding, el vector numérico que lo representa según su significado (Devlin et al., 2019).
\item \textbf{Modelo de lenguaje de gran escala (LLM):} modelo preentrenado sobre grandes corpus de texto, capaz de resolver tareas nuevas a partir de instrucciones y ejemplos (Brown et al., 2020).
\item \textbf{Alucinación:} respuesta plausible pero falsa producida por un modelo de lenguaje (Gao et al., 2023).
\item \textbf{Generación aumentada por recuperación (RAG):} enfoque que recupera información relevante de una base externa y la entrega al modelo como contexto para fundamentar su respuesta (Lewis et al., 2020).
\item \textbf{Base de datos vectorial:} almacén de embeddings en el que se buscan los fragmentos más cercanos a una consulta por similitud (Gao et al., 2023).
\item \textbf{Visión por computador:} campo que permite a las máquinas extraer información de imágenes mediante tareas como la clasificación, la detección y la recuperación por contenido (Szeliski, 2022).
\item \textbf{CNN y ResNet:} redes que extraen patrones de una imagen mediante convoluciones (LeCun et al., 2015); las ResNet añaden conexiones de salto para entrenar redes profundas (He et al., 2016).
\item \textbf{Vision Transformer (ViT):} arquitectura que divide la imagen en parches y les aplica autoatención (Dosovitskiy et al., 2021).
\item \textbf{Fusión multimodal:} forma de combinar información de distinta naturaleza, como texto e imágenes, de manera temprana, intermedia o tardía (Baltrušaitis et al., 2019).
\item \textbf{Agente conversacional (chatbot):} sistema que sostiene un diálogo con el usuario en lenguaje natural (Adamopoulou y Moussiades, 2020).
\item \textbf{Producto mínimo viable (PMV):} versión de un producto que permite obtener el mayor aprendizaje validado sobre sus usuarios con el menor esfuerzo (Ries, 2011); en esta investigación es la versión funcional, de alcance mínimo, que implementa la arquitectura propuesta.
\item \textbf{Prototipo navegable de alta fidelidad:} representación interactiva de la interfaz que permite recorrer sus pantallas sin que la funcionalidad esté implementada (Rudd et al., 1996).
\item \textbf{Scrum Solo:} adaptación de Scrum para proyectos de software desarrollados por una sola persona, que conserva el trabajo en iteraciones cortas (sprints) y reparte los roles entre el desarrollador, el cliente, un orientador y un grupo de validación (Pagotto et al., 2016).
\item \textbf{Etapa de preventa:} fase en la que el cliente consulta disponibilidad, características y precios, y recibe recomendaciones, antes del pago y el despacho (Liu et al., 2023).
\end{enumerate}

%------------------------------------------------------------------------------
```
## Marco metodológico {#sec:metodologia}

### Tipo, nivel y diseño de investigación

La investigación es de tipo aplicada y de carácter tecnológico, ya que busca resolver un problema concreto mediante el diseño y la implementación de una solución tecnológica, y se inscribe en el paradigma de la investigación en ciencias del diseño (design science research), orientado a construir y evaluar un artefacto, en este caso la arquitectura de la plataforma y el producto mínimo viable funcional que la implementa (Hevner et al., 2004). El enfoque es mixto (Hernández-Sampieri y Mendoza, 2018), pues es cualitativo en el levantamiento de requisitos y en el análisis de las entrevistas, y cuantitativo en la medición de los indicadores sobre el PMV y en la consolidación de las valoraciones de la validación.

El nivel de investigación es propositivo, porque el estudio formula y fundamenta una propuesta de solución para la atención al cliente de los microemprendimientos; la fase de validación incorpora además un componente descriptivo. El diseño es no experimental y transversal (Hernández-Sampieri y Mendoza, 2018), porque no se manipulan variables sobre los participantes y el artefacto se evalúa en un único periodo, entre octubre y diciembre de 2026, mediante pruebas del PMV con el corpus de consultas, pruebas de carga, escenarios de calidad, la prueba de usabilidad del panel de configuración y el juicio de expertos. El despliegue en producción y la prueba de campo con clientes reales quedan fuera del alcance del estudio.

### Método de investigación y metodología de desarrollo de la solución

El desarrollo se organiza en fases sucesivas, cada una alineada con uno o más de los objetivos específicos planteados:

<!-- lista: enumerate [leftmargin=1.2cm,itemsep=6pt] -->
1. **Análisis del problema y levantamiento de requisitos.** A partir de entrevistas a microemprendedores y del análisis de historiales de conversación reales, se caracteriza el proceso actual de atención y se definen los requisitos funcionales y de calidad de la plataforma.
2. **Diseño de la arquitectura general (OE1).** Se diseña la arquitectura general, que integra el motor conversacional basado en generación aumentada por recuperación y el componente de visión por computador, con criterios de eficiencia y de despliegue en entornos de recursos limitados.
3. **Diseño detallado del módulo de personalización (OE2).** Se especifica el módulo que permite configurar el catálogo, los precios, las políticas de envío y el tono de comunicación sin requerir conocimientos técnicos. Su interfaz se representa primero en bocetos de baja fidelidad y luego en un prototipo navegable de alta fidelidad, con el que se revisa el flujo de configuración antes de implementarlo (Rudd et al., 1996).
4. **Diseño del componente multimodal (OE3).** Se define el análisis de las imágenes de producto y la estrategia de fusión visual--textual que alimenta las recomendaciones.
5. **Construcción del PMV funcional (OE1 a OE3).** Se definen las interfaces entre los componentes y el modelo de despliegue, y se implementan en iteraciones cortas el motor conversacional con RAG, el componente de visión y el panel de configuración, desplegados en un entorno controlado.
6. **Evaluación del artefacto (OE4).** Se evalúan la arquitectura y el PMV mediante pruebas con el corpus de consultas, pruebas de carga, escenarios de calidad, la prueba de usabilidad del panel de configuración y el juicio de expertos.
7. **Análisis de resultados y conclusiones.** Se verifica el cumplimiento de los criterios de validación, se interpretan los hallazgos y se formulan las conclusiones y recomendaciones.
<!-- fin de lista -->

Las fases 2 a 5 corresponden a la construcción del artefacto y la fase 6, a su evaluación. Si algún criterio de validación no se cumple, el diseño y el PMV se ajustan y se vuelven a evaluar, siguiendo el ciclo de construcción y evaluación propio de la investigación en ciencias del diseño (Hevner et al., 2004). La Figura~\ref{fig:metodo} representa este flujo, junto con el producto que se obtiene en cada fase.

#### Marco de trabajo para la construcción del PMV

La construcción del PMV (fase 5) se organiza con Scrum Solo, una adaptación de Scrum para proyectos de software que desarrolla una sola persona (Pagotto et al., 2016). Scrum está pensado para equipos en los que el dueño del producto, el Scrum Master y los desarrolladores son personas distintas (Schwaber y Sutherland, 2020), una división que no existe en una investigación individual. Scrum Solo conserva el trabajo en sprints, la pila del producto y la pila del sprint, y reparte las responsabilidades entre el desarrollador, el cliente o dueño del producto, un orientador que acompaña el proceso y un grupo de validación formado por usuarios que evalúan el producto (Pagotto et al., 2016).

En esta investigación, el tesista asume el desarrollo y la gestión del producto, el asesor cumple el papel de orientador y los microemprendimientos de M1 forman el grupo de validación. Los requisitos obtenidos en la fase 1 conforman la pila del producto, que se desarrolla en sprints de dos semanas; al cierre de cada sprint, el incremento se revisa con el asesor y, cuando corresponde, con el grupo de validación. Los sprints ocurren dentro del ciclo de construcción y evaluación de la Figura~\ref{fig:metodo}, de modo que Scrum Solo ordena el trabajo de la fase 5 dentro del método de investigación.

#### Modelos considerados para el PMV

El PMV usa modelos preentrenados, accesibles mediante interfaces de programación, y les entrega el conocimiento del negocio por recuperación, de modo que no hace falta reentrenarlos cada vez que cambia el catálogo (Gao et al., 2023). Para la generación de respuestas y el análisis de las imágenes se compararán modelos multimodales de visión y lenguaje de las familias Gemini (Gemini Team, 2023) y GPT-4o (OpenAI, 2024), que procesan texto e imagen en una misma consulta. Para la recuperación sobre el catálogo se considera el modelo de representaciones vectoriales multilingüe E5 (Wang et al., 2024), que admite consultas en español, y CLIP (Radford et al., 2021), que representa imágenes y textos en un mismo espacio y permite buscar productos a partir de una fotografía. La elección final se hará en la fase 2 con el subconjunto de desarrollo del corpus: cada combinación se compara por su tiempo de respuesta, su costo por conversación y la proporción de consultas que resuelve, que son los mismos indicadores de D1 y D3.

```latex
\begin{figure}[!htbp]
\centering
\caption{Método de investigación: fases, productos y ciclo de construcción y evaluación}
\label{fig:metodo}
\begin{tikzpicture}[
  font=\sffamily\footnotesize,
  node distance=4.5mm,
  every node/.append style={execute at begin node={\hyphenpenalty=10000\exhyphenpenalty=10000}},
  fase/.style={draw=black!70, fill=black!7, rounded corners=2pt, text width=64mm,
               minimum height=11mm, align=center, inner sep=3pt, line width=0.6pt},
  prod/.style={draw=black!55, dashed, rounded corners=2pt, text width=38mm,
               minimum height=9mm, align=center, inner sep=2.5pt, font=\sffamily\scriptsize},
  deci/.style={draw=black!70, fill=white, diamond, aspect=2.6, inner sep=1pt,
               align=center, text width=34mm, line width=0.6pt},
  lim/.style={draw=black!70, fill=black!18, rounded corners=8pt, text width=38mm,
              minimum height=7mm, align=center, font=\sffamily\footnotesize\bfseries},
  flecha/.style={-{Stealth[length=2.2mm]}, line width=0.6pt, black!75},
  enlace/.style={-{Stealth[length=1.6mm]}, dashed, black!50, line width=0.5pt}
]
\node[lim] (ini) {Inicio};
\node[fase, below=of ini] (f1) {\textbf{1. Análisis del problema y levantamiento de requisitos}\\[1pt]
      {\scriptsize Entrevistas (M1) y análisis documental del corpus (M2)}};
\node[fase, below=of f1] (f2) {\textbf{2. Diseño de la arquitectura general (OE1)}\\[1pt]
      {\scriptsize Motor conversacional con RAG y componente de visión}};
\node[fase, below=of f2] (f3) {\textbf{3. Diseño del módulo de personalización (OE2)}\\[1pt]
      {\scriptsize Bocetos de baja fidelidad y prototipo navegable}};
\node[fase, below=of f3] (f4) {\textbf{4. Diseño del componente multimodal (OE3)}\\[1pt]
      {\scriptsize Estrategia de fusión visual y textual}};
\node[fase, below=of f4] (f5) {\textbf{5. Construcción del PMV funcional (OE1 a OE3)}\\[1pt]
      {\scriptsize Interfaces, despliegue y sprints de Scrum Solo}};
\node[fase, below=of f5] (f6) {\textbf{6. Evaluación del artefacto (OE4)}\\[1pt]
      {\scriptsize Pruebas con el corpus (M2) y de carga, SUS (M1) y juicio de expertos (M3)}};
\node[deci, below=4mm of f6] (d) {¿Se cumplen los criterios de validación?};
\node[fase, below=4mm of d] (f7) {\textbf{7. Análisis de resultados y conclusiones}};
\node[lim, below=of f7] (fin) {Fin};

\foreach \a/\b in {ini/f1, f1/f2, f2/f3, f3/f4, f4/f5, f5/f6, f6/d}
  \draw[flecha] (\a) -- (\b);
\draw[flecha] (d) -- node[right, font=\sffamily\scriptsize]{Sí} (f7);
\draw[flecha] (f7) -- (fin);

% ciclo de ajuste
\draw[flecha] (d.west) -- node[above, font=\sffamily\scriptsize]{No} ++(-8mm,0) |- (f2.west);
\node[font=\sffamily\scriptsize, align=center, anchor=east] at ([xshift=-9mm]f4.west) {Ajuste\\del diseño};

% productos
\foreach \f/\t in {
  f1/{Requisitos funcionales y de calidad; corpus codificado},
  f2/{Vista de componentes de la arquitectura},
  f3/{Prototipo navegable del panel de configuración},
  f4/{Especificación del componente multimodal},
  f5/{Especificación de la arquitectura y PMV funcional},
  f6/{Indicadores medidos, V de Aiken, SUS y escenarios satisfechos},
  f7/{Conclusiones y recomendaciones}}{
  \node[prod, right=6mm of \f] (p\f) {\t};
  \draw[enlace] (\f.east) -- (p\f.west);
}

% ciclo de ciencias del diseño
\draw[decorate, decoration={brace, amplitude=5pt, mirror}, line width=0.6pt, black!70]
  ([xshift=-24mm]f2.north west) -- ([xshift=-24mm]f5.south west)
  node[midway, left=6pt, rotate=90, anchor=south, font=\sffamily\scriptsize\bfseries]{Construcción};
\draw[decorate, decoration={brace, amplitude=5pt, mirror}, line width=0.6pt, black!70]
  ([xshift=-24mm]f6.north west) -- ([xshift=-24mm]d.south -| f6.west)
  node[midway, left=6pt, rotate=90, anchor=south, font=\sffamily\scriptsize\bfseries]{Evaluación};
\end{tikzpicture}
\notafig{Las fases 2 a 5 construyen el artefacto y la fase 6 lo evalúa; si algún criterio de validación no se cumple, el diseño y el PMV se ajustan y se vuelven a evaluar. Los recuadros punteados indican el producto de cada fase; la fase 5 entrega la especificación completa de la arquitectura y el producto mínimo viable (PMV) funcional que la implementa. M1, M2 y M3 corresponden a las muestras descritas en la sección de población y muestra.}{Elaboración propia, basada en el ciclo de construcción y evaluación de Hevner et al. (2004).}
\end{figure}

```
### Población y muestra

La población está constituida por el conjunto de microemprendimientos peruanos que venden sus productos a través de redes sociales y aplicaciones de mensajería y que enfrentan el problema descrito. Para el estudio se consideran tres muestras intencionales, es decir, no probabilísticas (Hernández-Sampieri y Mendoza, 2018), que se toman entre octubre y diciembre de 2026:

<!-- lista: itemize [leftmargin=1.2cm,itemsep=6pt] -->
- **M1. Microemprendimientos:** entre cinco y ocho microemprendimientos de Lima Metropolitana pertenecientes a rubros con alto componente visual, como moda, calzado y accesorios, hasta alcanzar la saturación de la información (Hernández-Sampieri y Mendoza, 2018). Participan en el levantamiento de requisitos, en octubre de 2026, y, como grupo de validación, en la prueba de usabilidad del panel de configuración del PMV, en diciembre de 2026.
- **M2. Corpus de consultas:** consultas de preventa extraídas de los historiales de conversación facilitados por los microemprendimientos de M1, previo consentimiento informado y anonimización de los datos personales, conforme a la Ley N.º~29733 (Congreso de la República del Perú, 2011). Se reúne en octubre de 2026 y sirve para construir los escenarios de calidad y para medir, al ejecutarlo en el PMV, los indicadores de resolución de consultas. Su tamaño se calcula con la fórmula para estimar una proporción, n = z\textsuperscript{2}p(1 $-$ p)/e\textsuperscript{2} (Cochran, 1977), con un nivel de confianza de 95% (z = 1.96) y p = 0.5, que da el tamaño más conservador. Con un error de 5%, la evaluación de D3.1 requiere al menos 385 consultas; con un error de 10%, la de D3.2 requiere al menos 97 consultas con imagen. Como el 20% del corpus se reserva para el desarrollo, el corpus deberá reunir al menos 482 consultas, de las cuales al menos 122 incluyan una imagen.
- **M3. Panel de expertos:** cinco especialistas en arquitectura de software, inteligencia artificial y comercio electrónico, encargados de evaluar el diseño del artefacto en diciembre de 2026, una vez construido el PMV. El número se ubica dentro del rango de tres a diez expertos recomendado para estimar la validez de contenido (Lynn, 1986).
<!-- fin de lista -->

El muestreo intencional se justifica por las condiciones del estudio, que requieren tanto negocios representativos del perfil de interés como especialistas capaces de evaluar la calidad de la propuesta.

Las unidades de análisis son el microemprendimiento, en M1; la consulta de preventa, en M2; y el experto, en M3. En las pruebas del PMV, la unidad de análisis es cada consulta del subconjunto de evaluación.

Para que la evaluación no use las mismas consultas con las que se ajusta el PMV, el corpus se divide en dos subconjuntos mediante una partición estratificada por tipo de consulta, que conserva en ambos la proporción de consultas con imagen (Raschka, 2018). El subconjunto de desarrollo, con el 20% de las consultas, se usa para elegir los modelos y ajustar las instrucciones y la recuperación; el de evaluación, con el 80% restante, se reserva para medir los indicadores de D1 y D3 una sola vez, con la versión final del PMV.

### Fuente de datos

La fuente de datos es principalmente primaria, ya que parte del estudio consiste en obtener los datos de forma directa: las entrevistas a microemprendedores durante el levantamiento de requisitos, las valoraciones recogidas en el juicio de expertos y los registros de ejecución del PMV (tiempos de respuesta, conversaciones atendidas y consumo de los modelos) obtenidos durante las pruebas. Esta fuente se complementa con fuentes secundarias, como los conjuntos de datos públicos de recomendación conversacional que sustentan las decisiones de diseño y las estadísticas oficiales empleadas para caracterizar el contexto del problema (Cámara Peruana de Comercio Electrónico, 2025; Ministerio de la Producción, 2025).

### Técnicas e instrumentos

Las técnicas e instrumentos se seleccionaron en función de los indicadores definidos en la Tabla~\ref{tab:operacionalizacion}:

<!-- lista: itemize [leftmargin=1.2cm,itemsep=6pt] -->
- **Entrevista semiestructurada**, aplicada a M1 mediante una guía de entrevista, para caracterizar el proceso actual de atención y obtener los requisitos de la plataforma.
- **Análisis documental**, aplicado a M2 mediante una ficha de registro y codificación de consultas, para clasificar las consultas de preventa por tipo. Esta técnica se aplica también a la especificación de la arquitectura y al panel de configuración del PMV, mediante una matriz de trazabilidad y una lista de verificación, para medir los indicadores D1.1, D1.2 y D2.1.
- **Prueba funcional con el corpus**, aplicada al subconjunto de evaluación de M2 mediante un protocolo de casos de prueba y una ficha de evaluación de respuestas, para medir los indicadores D3.1 y D3.2; la prueba se repite con el componente de visión desactivado para obtener D3.3. Antes de la prueba, para cada consulta se registra la respuesta de referencia a partir del catálogo del negocio, y el microemprendedor de M1 la confirma. Dos evaluadores califican por separado cada respuesta del PMV como correcta o incorrecta frente a esa referencia, y su acuerdo se mide con el coeficiente kappa de Cohen (1960), que deberá ser de al menos 0.61, nivel considerado sustancial (Landis y Koch, 1977).
- **Prueba de carga**, aplicada al PMV mediante scripts que generan conversaciones simultáneas y registran el tiempo, el número de conversaciones atendidas y el consumo de los modelos, para medir los indicadores D1.3 a D1.5.
- **Juicio de expertos**, aplicado a M3 mediante una ficha de validación, en la que cada experto valora la pertinencia, coherencia, suficiencia y factibilidad del diseño de la arquitectura (indicador D4.1), siguiendo el procedimiento de cuantificación de la validez de contenido por criterio de jueces (Escurra, 1988).
- **Evaluación basada en escenarios de calidad**, adaptada del método ATAM (Kazman et al., 2000), mediante una plantilla de escenarios y un árbol de utilidad, para medir los indicadores D4.2 y D4.3; los escenarios de eficiencia se contrastan con los valores de D1.3 a D1.5 medidos en el PMV.
- **Prueba de usabilidad**, aplicada a M1 sobre el panel de configuración del PMV mediante el cuestionario System Usability Scale, SUS (Brooke, 1996), para medir el indicador D2.5; durante la prueba se registran además las tareas completadas, los errores y el tiempo de cada participante al configurar un agente (indicadores D2.2 a D2.4).
<!-- fin de lista -->

### Método de análisis de datos

Las entrevistas se analizarán mediante codificación temática (Braun y Clarke, 2006), con el fin de identificar las tareas, las dificultades y los requisitos del proceso de atención. Las consultas del corpus se clasificarán por tipo (disponibilidad, características, precio, recomendación y consulta con imagen) y se analizarán con estadística descriptiva (frecuencias y porcentajes). Un modelo de lenguaje puede dar respuestas distintas a una misma entrada, y fijar la temperatura en cero reduce esa variación, aunque no la elimina (Ouyang et al., 2025). Por eso, todas las pruebas del PMV se ejecutan con la misma versión del modelo, la misma temperatura, las mismas instrucciones y la misma configuración de recuperación, y cada consulta se ejecuta cinco veces; los indicadores se informan con su media y su desviación estándar. Los tiempos de respuesta, la capacidad y el costo por conversación medidos en el PMV se resumirán con su promedio, su mínimo y su máximo. La validez del artefacto se cuantificará con el coeficiente V de Aiken (Aiken, 1985), y se considerará válido cada criterio que obtenga un valor igual o superior a 0.80 (Escurra, 1988); la usabilidad del panel de configuración se medirá con el puntaje SUS, que se contrastará con el valor de referencia de 68 (Sauro y Lewis, 2016); y el cumplimiento de los escenarios de calidad se expresará como el porcentaje de escenarios de importancia alta satisfechos. Finalmente, el cumplimiento de cada objetivo se determinará comparando estos resultados con los criterios de validación establecidos en la sección~\ref{subsec:criterios}.

```latex
%==============================================================================
%  CAPITULO III
%==============================================================================
```
# Desarrollo del trabajo de investigación

Este capítulo presenta el desarrollo del diseño de la plataforma, siguiendo las fases descritas en el marco metodológico. Cada sección corresponde a uno de los objetivos específicos planteados en el Capítulo~I: la especificación de requisitos y la arquitectura general (OE1), el módulo de personalización sin código (OE2), el componente multimodal de análisis de imágenes (OE3) y la construcción del producto mínimo viable funcional que implementa la arquitectura.

```latex
%------------------------------------------------------------------------------
```
## Análisis y especificación de requisitos

### Caracterización del proceso actual de atención

```latex
\pendiente{codificación temática de las entrevistas a los microemprendimientos de M1 y descripción del corpus M2 por tipo de consulta, con frecuencias y porcentajes.}

```
### Requisitos funcionales y de calidad de la plataforma

Los requisitos de la plataforma se obtienen de dos fuentes. Los requisitos funcionales concretan el alcance del estudio: la atención de consultas de preventa con información del catálogo, la interpretación de las imágenes que envía el cliente, la configuración del agente sin conocimientos técnicos y la atención por canales de prueba. Los requisitos de calidad trasladan a la plataforma los criterios de validación de la sección~\ref{subsec:criterios}, de modo que cada uno puede verificarse con un indicador del artefacto. La Tabla~\ref{tab:requisitos} los presenta junto con el componente que los atiende y el indicador que los verifica.

```latex
\begin{longtable}{>{\raggedright\arraybackslash}p{1.45cm}
                  >{\raggedright\arraybackslash}p{5.95cm}
                  >{\raggedright\arraybackslash}p{2.95cm}
                  >{\raggedright\arraybackslash}p{1.95cm}}
\caption{Requisitos funcionales y de calidad de la plataforma}
\label{tab:requisitos}\\
\hline
\textbf{Código} & \textbf{Requisito} & \textbf{Componente} & \textbf{Indicador} \\
\hline
\endfirsthead
\caption[]{Requisitos funcionales y de calidad de la plataforma (continuación)}\\
\hline
\textbf{Código} & \textbf{Requisito} & \textbf{Componente} & \textbf{Indicador} \\
\hline
\endhead
\hline
\endfoot
RF01 & El microemprendedor registra su negocio y su cuenta desde el panel, sin intervención de un técnico. & Personalización & D2.2 \\
RF02 & El microemprendedor registra sus productos con nombre, categoría, descripción, características, precio y variantes de talla y color, cada una con su stock. & Personalización & D2.1 \\
RF03 & A partir de la fotografía de un producto, la plataforma propone su nombre, categoría, colores y características para que el microemprendedor los revise. & Personalización y visión & D2.2, D2.4 \\
RF04 & El microemprendedor configura las políticas de envío, el horario de atención, los medios de pago, las condiciones de cambio y el tono de comunicación del agente. & Personalización & D2.1 \\
RF05 & El agente responde consultas de disponibilidad, características, precio y recomendación con la información vigente del catálogo del negocio. & Motor conversacional & D3.1 \\
RF06 & El agente interpreta la imagen que envía el cliente y ofrece los productos del catálogo más parecidos. & Componente multimodal & D3.2, D3.3 \\
RF07 & El agente atiende por un chat web y por un bot de Telegram, y mantiene el contexto de cada conversación. & Canales & D1.1 \\
RF08 & La plataforma registra, por cada respuesta, el tiempo total y el de cada etapa, los tokens consumidos, el costo estimado y la versión de la configuración empleada. & Motor conversacional & D1.3, D1.5 \\
\hline
RC01 & Eficiencia temporal: el tiempo medio de respuesta no supera los 10 segundos. & Arquitectura & D1.3 \\
RC02 & Capacidad: la plataforma atiende al menos la demanda pico de conversaciones simultáneas del negocio. & Arquitectura & D1.4 \\
RC03 & Costo: el costo por conversación es menor que el de la atención manual. & Arquitectura & D1.5 \\
RC04 & Modificabilidad: el proveedor de modelos, los modelos de representación y los canales se reemplazan sin modificar los demás componentes. & Arquitectura & D1.2 \\
RC05 & Usabilidad: el panel de configuración alcanza un puntaje SUS de al menos 68. & Personalización & D2.5 \\
RC06 & Reproducibilidad: la versión del modelo, la temperatura, las instrucciones y los parámetros de recuperación se fijan en archivos versionados y cada respuesta registra la configuración que la produjo. & Motor conversacional & D3.1 a D3.3 \\
RC07 & Protección de datos: cada negocio accede solo a su información, el corpus se anonimiza y los canales no conservan la identidad del cliente. & Arquitectura & D4.2 \\
\end{longtable}
\notatab{RF = requisito funcional; RC = requisito de calidad. Los indicadores se definen en la Tabla~\ref{tab:operacionalizacion}. RC06 responde a la variabilidad de las respuestas de los modelos de lenguaje aun con temperatura cero (Ouyang et al., 2025), y RC07, a la Ley N.º~29733 (Congreso de la República del Perú, 2011) y al requisito de proteger los datos de cada negocio en servicios compartidos (Xie et al., 2026).}{Elaboración propia.}

%------------------------------------------------------------------------------
```
## Diseño de la arquitectura general de la plataforma (OE1)

### Visión general de la arquitectura

La plataforma se diseñó como un monolito modular: una sola aplicación, desplegada en un único servidor, organizada en módulos con responsabilidades separadas que se comunican mediante interfaces explícitas. Esta forma permite operar la plataforma con los recursos de un servidor modesto, sin la infraestructura que exigiría distribuir los componentes en servicios independientes, y conserva a la vez la separación que requiere el requisito de modificabilidad (RC04).

La división en módulos sigue los dos marcos que sustentan los componentes del artefacto. Del sistema de recomendación conversacional se toman sus tres componentes desacoplados (Gao et al., 2021): los canales cumplen el papel de la interfaz con el usuario; el motor conversacional, el de la estrategia conversacional; y la recuperación sobre el catálogo, junto con el componente de visión, el del motor de recomendación. Del enfoque RAG se toma la secuencia de recuperación, aumento del contexto y generación (Gao et al., 2023), que el motor conversacional ejecuta en cada respuesta. A estos módulos se suman el panel de configuración, por el que el negocio aporta el conocimiento que el motor recupera, y el registro de métricas. La Figura~\ref{fig:arquitectura} muestra los módulos y sus dependencias.

```latex
\begin{figure}[!htbp]
\centering
\caption{Vista de componentes de la arquitectura de la plataforma}
\label{fig:arquitectura}
\begin{tikzpicture}[
  font=\sffamily\scriptsize,
  every node/.append style={execute at begin node={\hyphenpenalty=10000\exhyphenpenalty=10000}},
  comp/.style={draw=black!70, fill=black!7, rounded corners=2pt, align=center,
               text width=27mm, minimum height=12mm, inner sep=2pt, line width=0.6pt},
  ext/.style={draw=black!60, dashed, rounded corners=2pt, align=center,
              text width=27mm, minimum height=10mm, inner sep=2pt},
  actor/.style={align=center, font=\sffamily\scriptsize\bfseries},
  flecha/.style={-{Stealth[length=1.8mm]}, line width=0.55pt, black!75},
  punteada/.style={-{Stealth[length=1.6mm]}, dashed, line width=0.5pt, black!60}
]
% Columnas: 0, 3.35, 6.7 y 10.05 cm; filas de arriba hacia abajo.
\node[actor] (cliente) at (0, 0) {Cliente};
\node[actor] (dueno) at (10.05, 0) {Microemprendedor};
\node[comp] (canales) at (0, -1.45) {\textbf{Canales}\\chat web, bot de Telegram y API de mensajes};
\node[ext] (config) at (3.35, -1.45) {Configuración versionada (archivos)};
\node[comp] (panel) at (10.05, -1.45) {\textbf{Panel de configuración} sin código};
\node[comp] (motor) at (0, -3.45) {\textbf{Motor conversacional}\\recuperación, contexto, generación y registro de métricas};
\node[comp] (vision) at (3.35, -3.45) {\textbf{Componente multimodal}\\análisis de imágenes y fusión};
\node[comp] (catalogo) at (10.05, -3.45) {\textbf{Catálogo}\\productos, variantes, fotos y políticas};
\node[comp] (recup) at (0, -5.45) {\textbf{Recuperación}\\representaciones de texto (E5) e imagen (CLIP)};
\node[comp] (proveedor) at (3.35, -5.45) {\textbf{Proveedor de modelos}\\adaptadores Gemini y GPT-4o};
\node[ext] (api) at (6.7, -5.45) {API del modelo multimodal (externa)};
\node[comp] (indexador) at (10.05, -5.45) {\textbf{Indexador}\\actualiza las representaciones};
\node[draw=black!70, fill=white, rounded corners=2pt, align=center, minimum width=127mm,
      minimum height=10mm, line width=0.6pt] (bd) at (5.025, -7.3)
      {\textbf{Base de datos relacional y vectorial}\\catálogo, conversaciones, métricas y representaciones};

\draw[flecha] (cliente) -- (canales);
\draw[flecha] (dueno) -- (panel);
\draw[flecha] (canales) -- (motor);
\draw[punteada] (config.south) -- (motor.north east);
\draw[flecha] (panel) -- (catalogo);
\draw[flecha] (catalogo) -- (indexador);
\draw[flecha] (motor) -- (vision);
\draw[flecha] (motor) -- (recup);
\draw[flecha] (motor.south east) -- (proveedor.north west);
\draw[flecha] (vision) -- (proveedor);
\draw[flecha] (proveedor) -- (api);
\draw[flecha] (recup) -- (recup |- bd.north);
\draw[flecha] (indexador) -- (indexador |- bd.north);
\draw[flecha] (motor.west) -- ++(-3.5mm, 0) |- (bd.west);
\end{tikzpicture}
\notafig{Las flechas indican dependencias de uso; la flecha discontinua indica que el motor lee su configuración de archivos versionados. Los recuadros con línea discontinua son elementos fuera de la aplicación. El catálogo se guarda en la base de datos, de la que el motor lee el precio y el stock vigentes al responder, y el indexador mantiene las representaciones vectoriales de productos, fotos y políticas. E5 = modelo multilingüe de representación de textos (Wang et al., 2024); CLIP = modelo de representación conjunta de imágenes y textos (Radford et al., 2021).}{Elaboración propia.}
\end{figure}
```

Toda la información del catálogo pertenece a un negocio, y cada consulta a la base de datos se filtra por ese negocio, de modo que varios microemprendimientos comparten la plataforma sin acceder a la información de los demás (RC07). La configuración que afecta a las respuestas, es decir, el modelo y su versión, la temperatura, las instrucciones, los parámetros de recuperación y los de visión, se guarda en archivos versionados y no en el código. Al iniciar, la plataforma calcula una huella SHA-256 del contenido de esos archivos y la registra con cada respuesta, lo que permite comprobar que las ejecuciones de una evaluación usan exactamente la misma configuración (RC06), condición necesaria porque fijar la temperatura en cero reduce, pero no elimina, la variación de las respuestas de un modelo de lenguaje (Ouyang et al., 2025).

### Diseño del motor conversacional basado en RAG

El motor conversacional atiende cada mensaje del cliente mediante la secuencia de recuperación, aumento del contexto y generación que caracteriza a los sistemas RAG (Gao et al., 2023; Lewis et al., 2020). Para cada mensaje ejecuta los siguientes pasos:

<!-- lista: enumerate [leftmargin=1.2cm,itemsep=4pt] -->
1. **Contexto de la conversación.** Recupera la conversación a la que pertenece el mensaje y sus últimos diez turnos, que forman el historial que recibe el modelo.
2. **Análisis de la imagen.** Si el mensaje incluye una fotografía y el componente de visión está activado, la analiza según la sección~\ref{sec:multimodal}.
3. **Recuperación.** Forma la consulta con el mensaje actual y el mensaje anterior del cliente, de modo que las preguntas que continúan una conversación (``¿y en negro?'') conserven su referente, y la representa con el modelo multilingüe E5, que distingue las consultas de los documentos mediante prefijos (Wang et al., 2024). La búsqueda calcula la similitud coseno con las representaciones de los productos del negocio y devuelve los cinco más cercanos. Las políticas del negocio, que son pocas y breves, se entregan siempre al modelo.
4. **Datos vigentes.** Las representaciones del índice contienen solo la descripción de los productos; el precio y el stock de cada variante se leen de la base de datos en el momento de responder. Así, un cambio de stock se refleja de inmediato en las respuestas sin reconstruir el índice.
5. **Aumento del contexto y generación.** Construye las instrucciones del sistema con las reglas del agente, el tono configurado por el negocio, los productos recuperados con sus variantes, precios y existencias, y las políticas, y las entrega al modelo junto con el historial. La generación se realiza con temperatura cero.
6. **Registro.** Guarda el mensaje del cliente, la respuesta y una fila de métricas con el tiempo total, desde la recepción hasta el envío, el tiempo de cada etapa (análisis de imagen, recuperación y generación), los tokens de entrada y salida, el costo estimado en soles, el modelo y la versión que reportó el proveedor, y los productos recuperados (RF08).
<!-- fin de lista -->

Las instrucciones del sistema restringen al agente a la información del catálogo y de las políticas que recibe, con el fin de reducir las alucinaciones, es decir, las respuestas plausibles pero falsas (Gao et al., 2023). Si el proveedor del modelo falla, el cliente recibe un mensaje de disculpa y la falla queda registrada, de modo que también se contabiliza en las pruebas. La Tabla~\ref{tab:parametros} resume los parámetros con los que se configuró el motor y el componente multimodal en el PMV.

```latex
\begin{table}[!htbp]
\centering
\caption{Parámetros versionados del motor conversacional y del componente multimodal}
\label{tab:parametros}
\begin{tabular}{>{\raggedright\arraybackslash}p{5.0cm} >{\raggedright\arraybackslash}p{8.1cm}}
\hline
\textbf{Parámetro} & \textbf{Valor en el PMV} \\
\hline
Modelo de generación y de análisis de imágenes & Modelo multimodal de la familia Gemini (Gemini Team, 2023), con versión fija; adaptador alternativo para la familia GPT-4o (OpenAI, 2024) \\
Temperatura & 0 \\
Historial entregado al modelo & 10 turnos \\
Modelo de representación de textos & multilingual-E5 base (Wang et al., 2024) \\
Productos recuperados (\textit{top-k}) & 5 \\
Políticas del negocio & Siempre incluidas en el contexto \\
Modelo de representación de imágenes & CLIP ViT-B/32 (Radford et al., 2021) \\
Estrategia de recuperación por imagen & Fusión de rankings con RRF, constante $k = 60$ (Cormack et al., 2009) \\
Resolución del análisis de imágenes & Media \\
Componente de visión & Activado o desactivado por configuración \\
\hline
\end{tabular}
\notatab{RRF = fusión por rango recíproco. El modelo, la estrategia de visión y la resolución se eligen con el subconjunto de desarrollo del corpus, según la sección~\ref{sec:metodologia}; los valores de la tabla son los de la configuración inicial.}{Elaboración propia.}
\end{table}

%------------------------------------------------------------------------------
```
## Diseño del módulo de personalización sin código (OE2)

### Modelo de configuración del negocio

El módulo de personalización traduce el conocimiento del microemprendedor a la información que el motor conversacional recupera, en línea con las plataformas sin código que acercan la inteligencia artificial a usuarios no especialistas (Sundberg y Holmström, 2023). El modelo de configuración se organiza en torno al negocio, que tiene una cuenta de acceso, un nombre, un tono de comunicación, sus políticas y su catálogo. Cada producto tiene nombre, categoría, descripción, características libres en forma de pares ``nombre: valor'' y un precio base, y se desagrega en variantes de talla y color, cada una con su stock y, si corresponde, un precio propio. Las fotografías de cada producto alimentan tanto la vista del catálogo como la búsqueda por imagen. La Tabla~\ref{tab:configuracion} relaciona los parámetros requeridos por la definición del indicador D2.1 con el elemento del modelo que los almacena y la sección del panel en que se configuran.

```latex
\begin{table}[!htbp]
\centering
\caption{Parámetros del negocio configurables en el panel}
\label{tab:configuracion}
\begin{tabular}{>{\raggedright\arraybackslash}p{3.0cm} >{\raggedright\arraybackslash}p{5.6cm} >{\raggedright\arraybackslash}p{4.1cm}}
\hline
\textbf{Parámetro requerido} & \textbf{Elemento del modelo de configuración} & \textbf{Sección del panel} \\
\hline
Catálogo & Producto (nombre, categoría, descripción, características), variantes y fotografías & Productos; alta desde una fotografía \\
Precios & Precio base del producto y precio propio de la variante & Productos \\
Existencias & Stock de cada variante & Stock; Productos \\
Envío & Política de envío & Mi negocio \\
Horario, pagos y cambios & Políticas de horario, medios de pago y cambios & Mi negocio \\
Tono de comunicación & Tono del negocio & Mi negocio \\
\hline
\end{tabular}
\notatab{Los parámetros requeridos son los que definen el indicador D2.1 (Tabla~\ref{tab:operacionalizacion}); el horario, los pagos, los cambios y las existencias completan la información que el agente necesita para la preventa.}{Elaboración propia.}
\end{table}
```

Cada vez que el microemprendedor guarda un producto, una fotografía o una política, el indexador actualiza su representación vectorial, de modo que el agente usa el cambio desde la siguiente respuesta. Los cambios de stock no requieren esta actualización, porque las existencias se leen de la base de datos al responder.

### Prototipo navegable y panel de configuración

El flujo de configuración se representó primero en bocetos de baja fidelidad y luego en un prototipo navegable de alta fidelidad, una representación interactiva de la interfaz que permite recorrer sus pantallas sin que la funcionalidad esté implementada (Rudd et al., 1996). Los bocetos fijan la distribución de los elementos en la pantalla de un teléfono móvil, dado que el microemprendedor suele gestionar su negocio desde este dispositivo; la Figura~\ref{fig:bocetos} muestra los de las cuatro pantallas centrales del flujo.

```latex
\begin{figure}[!htbp]
\centering
\caption{Bocetos de baja fidelidad de las pantallas centrales del panel de configuración}
\label{fig:bocetos}
\begin{tikzpicture}[
  font=\sffamily\tiny,
  marco/.style={draw=black!70, rounded corners=6pt, line width=0.7pt},
  bloque/.style={fill=black!12, draw=none, rounded corners=1pt},
  caja/.style={draw=black!45, rounded corners=1.5pt, line width=0.4pt},
  linea/.style={line width=1.4pt, black!35, line cap=round},
  fina/.style={line width=0.8pt, black!25, line cap=round},
  rotulo/.style={font=\sffamily\scriptsize, align=center}
]
\newcommand{\telefono}[2]{%
  \draw[marco] (#1,0) rectangle ++(3,5.6);
  \draw[black!45] (#1,5.15) -- ++(3,0);
  \fill[bloque] (#1+0.2,5.24) rectangle ++(0.24,0.24);
  \draw[linea] (#1+0.55,5.36) -- ++(1.0,0);
  \draw[black!45] (#1,0.5) -- ++(3,0);
  \foreach \k in {0,...,4} \fill[black!25] (#1+0.35+\k*0.575,0.25) circle (0.07);
  \node[rotulo] at (#1+1.5,-0.35) {#2};
}
% (a) Inicio
\telefono{0}{(a) Inicio}
\draw[linea] (0.2,4.8) -- ++(1.7,0);
\fill[bloque] (0.2,4.25) rectangle ++(1.25,0.3);
\fill[black!55, rounded corners=1pt] (1.55,4.25) rectangle ++(1.25,0.3);
\draw[caja] (0.2,2.45) rectangle (2.8,4.05);
\draw[linea] (0.35,3.8) -- ++(1.3,0);
\fill[black!10] (0.35,3.5) rectangle ++(2.3,0.08); \fill[black!45] (0.35,3.5) rectangle ++(0.5,0.08);
\foreach \k in {0,...,3} { \draw[black!45] (0.45,3.2-\k*0.22) circle (0.06); \draw[fina] (0.6,3.2-\k*0.22) -- ++(1.6,0); }
\foreach \x/\y in {0.2/1.55, 1.55/1.55, 0.2/0.7, 1.55/0.7} { \draw[caja] (\x,\y) rectangle ++(1.25,0.72); \draw[linea] (\x+0.12,\y+0.28) -- ++(0.35,0); \draw[fina] (\x+0.12,\y+0.55) -- ++(0.8,0); }
% (b) Alta desde una foto
\telefono{3.6}{(b) Alta desde una foto}
\draw[linea] (3.8,4.8) -- ++(1.9,0);
\draw[fina] (3.8,4.55) -- ++(2.3,0);
\draw[caja, dashed] (3.8,1.75) rectangle (6.4,4.3);
\draw[black!45] (4.9,3.05) rectangle ++(0.4,0.3); \draw[black!45] (5.1,3.2) circle (0.09);
\draw[fina] (4.4,2.7) -- ++(1.4,0); \draw[fina] (4.6,2.5) -- ++(1.0,0);
\draw[fina] (3.8,1.25) -- ++(0.9,0);
\fill[black!55, rounded corners=1pt] (5.15,1.1) rectangle ++(1.25,0.3);
% (c) Revisión de la propuesta
\telefono{7.2}{(c) Revisión de la propuesta}
\fill[black!10, rounded corners=1pt] (7.4,4.35) rectangle ++(2.6,0.55);
\draw[fina] (7.55,4.72) -- ++(2.0,0); \draw[fina] (7.55,4.52) -- ++(1.5,0);
\foreach \k in {0,...,2} { \draw[fina] (7.4,4.1-\k*0.6) -- ++(0.6,0); \draw[caja] (7.4,3.7-\k*0.6) rectangle ++(2.6,0.28); }
\draw[fina] (7.4,2.3) -- ++(0.9,0);
\foreach \k in {0,1} \foreach \c in {0,...,3} \draw[caja] (7.4+\c*0.66,1.9-\k*0.36) rectangle ++(0.58,0.26);
\draw[caja] (7.3,0.62) rectangle (10.1,1.12);
\fill[black!55, rounded corners=1pt] (8.75,0.72) rectangle ++(1.25,0.3);
% (d) Stock
\telefono{10.8}{(d) Stock}
\draw[linea] (11.0,4.8) -- ++(0.9,0);
\fill[bloque] (11.0,4.2) rectangle ++(0.35,0.35); \draw[linea] (11.5,4.38) -- ++(1.2,0);
\foreach \k in {0,...,4} { \draw[fina] (11.05,3.85-\k*0.5) -- ++(0.8,0); \draw[caja] (12.45,3.72-\k*0.5) rectangle ++(1.15,0.28); \draw[black!45] (12.83,3.72-\k*0.5) -- ++(0,0.28); \draw[black!45] (13.22,3.72-\k*0.5) -- ++(0,0.28); }
\fill[black!35, rounded corners=1pt] (11.55,3.3) rectangle ++(0.45,0.12);
\draw[caja] (10.9,0.62) rectangle (13.7,1.12);
\fill[black!55, rounded corners=1pt] (12.35,0.72) rectangle ++(1.25,0.3);
\end{tikzpicture}
\notafig{(a) Inicio, con la lista de pasos pendientes y los indicadores del negocio; (b) alta de un producto a partir de su fotografía; (c) revisión de los datos que propone el componente multimodal, con las variantes y la barra para guardar; (d) actualización del stock de todas las variantes en una sola operación. Las barras inferiores representan la navegación entre las cinco secciones del panel.}{Elaboración propia.}
\end{figure}
```

El prototipo navegable reproduce, con el diseño visual definitivo y datos de ejemplo, el recorrido completo del microemprendedor: el registro de su negocio, la página de inicio, el alta de un producto desde una fotografía, la revisión de los datos que propone el componente multimodal, el catálogo, la actualización del stock, la configuración del negocio y la vista previa del agente. Se recorre en un navegador web, tanto en escritorio como en un teléfono móvil, y permite revisar el flujo de configuración con el grupo de validación sin depender del servidor del PMV. La Figura~\ref{fig:prototipo} muestra cuatro de sus pantallas.

```latex
\begin{figure}[!htbp]
\centering
\caption{Pantallas del prototipo navegable de alta fidelidad en un teléfono móvil}
\label{fig:prototipo}
\begin{minipage}[t]{0.235\linewidth}\centering
  {\setlength{\fboxsep}{0pt}\setlength{\fboxrule}{0.4pt}\fbox{\includegraphics[width=\dimexpr\linewidth-0.8pt\relax]{figuras/prototipo_inicio.png}}}\\[2pt]{\scriptsize (a) Inicio}
\end{minipage}\hfill
\begin{minipage}[t]{0.235\linewidth}\centering
  {\setlength{\fboxsep}{0pt}\setlength{\fboxrule}{0.4pt}\fbox{\includegraphics[width=\dimexpr\linewidth-0.8pt\relax]{figuras/prototipo_propuesta.png}}}\\[2pt]{\scriptsize (b) Propuesta de la IA}
\end{minipage}\hfill
\begin{minipage}[t]{0.235\linewidth}\centering
  {\setlength{\fboxsep}{0pt}\setlength{\fboxrule}{0.4pt}\fbox{\includegraphics[width=\dimexpr\linewidth-0.8pt\relax]{figuras/prototipo_stock.png}}}\\[2pt]{\scriptsize (c) Stock}
\end{minipage}\hfill
\begin{minipage}[t]{0.235\linewidth}\centering
  {\setlength{\fboxsep}{0pt}\setlength{\fboxrule}{0.4pt}\fbox{\includegraphics[width=\dimexpr\linewidth-0.8pt\relax]{figuras/prototipo_probar.png}}}\\[2pt]{\scriptsize (d) Probar asistente}
\end{minipage}
\notafig{(a) Página de inicio de un negocio recién registrado, con los pasos pendientes; (b) datos propuestos por el componente multimodal a partir de la fotografía, que el microemprendedor revisa antes de guardar; (c) stock con variantes agotadas y un cambio sin guardar; (d) vista previa del agente respondiendo una consulta con imagen. Los datos son de ejemplo.}{Elaboración propia.}
\end{figure}
```

El panel de configuración del PMV implementa el flujo del prototipo. El microemprendedor crea su cuenta y su negocio desde el propio panel, sin intervención de un técnico (RF01), y accede con un usuario y una contraseña que la plataforma almacena derivada con la función scrypt (Percival y Josefsson, 2016). El panel se organiza en cinco secciones:

<!-- lista: itemize [leftmargin=1.2cm,itemsep=4pt] -->
- **Inicio:** resume el estado del negocio (productos, variantes agotadas, conversaciones de los últimos siete días y tiempo medio de respuesta) y presenta una lista de los pasos que faltan para que el agente responda correctamente, con un enlace a cada uno.
- **Productos:** muestra el catálogo con su fotografía, precio y stock, con búsqueda y filtros por categoría, productos agotados y productos sin foto. El alta de un producto puede partir de una fotografía: el componente multimodal propone el nombre, la categoría, los colores y las características, y el microemprendedor los revisa, los corrige y completa el precio y el stock (RF03).
- **Stock:** reúne todas las variantes del catálogo para actualizar sus existencias en una sola operación.
- **Mi negocio:** permite editar el nombre del negocio, el tono de comunicación y las políticas de envío, horario, pagos y cambios, con ejemplos de redacción en cada campo.
- **Probar asistente:** ofrece una vista previa del chat con el catálogo vigente, que muestra además el tiempo y el costo de cada respuesta, y el enlace del chat para compartirlo con los clientes.
<!-- fin de lista -->

```latex
%------------------------------------------------------------------------------
```
## Diseño del componente multimodal de análisis de imágenes (OE3) {#sec:multimodal}

### Procesamiento de las imágenes enviadas por el cliente

Cuando el cliente envía una fotografía, el componente multimodal verifica que se trate de una imagen JPG, PNG o WEBP de hasta 5~MB y la analiza por dos vías complementarias:

<!-- lista: itemize [leftmargin=1.2cm,itemsep=4pt] -->
- **Descripción estructurada.** El modelo multimodal describe la imagen en un formato JSON validado con un esquema: categoría del producto, colores, una descripción breve, sus características y si corresponde a un artículo de moda. La resolución con que el modelo procesa la imagen se fija por configuración, porque determina los tokens que consume el análisis y, con ellos, su costo.
- **Representación visual.** El modelo CLIP proyecta la imagen en un espacio compartido de imágenes y textos (Radford et al., 2021), en el que se compara con las representaciones de las fotografías del catálogo, que el indexador calcula cuando el microemprendedor las sube. Un producto con varias fotografías se ubica según la más parecida a la del cliente.
<!-- fin de lista -->

El mismo análisis estructurado se reutiliza en el panel para proponer los datos de un producto a partir de su fotografía (RF03), con un esquema que añade el nombre y la talla. Las fotografías de los clientes se guardan solo en el almacenamiento local del servidor, y su conservación puede desactivarse por configuración.

### Estrategia de fusión visual--textual

Las dos vías producen sendos rankings de productos. La ruta textual busca la descripción generada, junto con el mensaje del cliente, mediante las representaciones E5 del catálogo; la ruta visual ordena los productos por la similitud de sus fotografías con la del cliente. La descripción aporta atributos explícitos, como el color o el tipo de prenda, que pueden contrastarse con el texto del catálogo, mientras que la representación visual capta la apariencia del producto aunque el catálogo no la describa con palabras. El componente admite tres estrategias:

<!-- lista: itemize [leftmargin=1.2cm,itemsep=4pt] -->
- **Solo visual:** ordena los productos únicamente por la similitud de sus fotografías con la del cliente.
- **Solo descripción:** busca los productos con la descripción generada por el modelo multimodal.
- **Fusión:** combina ambos rankings mediante la fusión por rango recíproco (RRF), que asigna a cada producto $d$ la puntuación
<!-- fin de lista -->

```latex
\begin{equation}
\mathrm{RRF}(d) = \sum_{r \in R} \frac{1}{k + r(d)},
\end{equation}

\noindent donde $R$ es el conjunto de rankings, $r(d)$ es la posición del producto $d$ en el ranking $r$ y $k$ es una constante que atenúa el peso de las primeras posiciones, para la que se adoptó el valor de 60 propuesto por sus autores (Cormack et al., 2009). Como la combinación se realiza sobre los resultados de cada modalidad y no sobre sus representaciones, corresponde a una fusión tardía (Baltrušaitis et al., 2019), que no exige entrenar un modelo conjunto y permite medir por separado el aporte de cada ruta.
```

La descripción de la imagen se entrega también al modelo que genera la respuesta, junto con los productos recuperados, para que pueda señalar diferencias entre lo que el cliente busca y lo que ofrece el catálogo. El componente se activa o desactiva por configuración: desactivado, la fotografía se ignora y el agente responde solo con el texto del cliente, lo que permite medir la ganancia multimodal D3.3 sobre las mismas consultas. La estrategia definitiva se elige con el subconjunto de desarrollo del corpus, junto con el modelo y la resolución, según el procedimiento de la sección~\ref{sec:metodologia}.

```latex
%------------------------------------------------------------------------------
```
## Construcción del producto mínimo viable funcional

### Interfaces entre componentes

Cada componente expone una interfaz que oculta su implementación, de modo que la implementación puede reemplazarse sin modificar a quienes la usan (RC04). La Tabla~\ref{tab:interfaces} describe las interfaces del PMV y las implementaciones disponibles para cada una. Además de las implementaciones reales, cada interfaz cuenta con una implementación simulada que no llama a servicios externos, con la que se ejecutan las pruebas automatizadas.

```latex
\begin{longtable}{>{\raggedright\arraybackslash}p{3.0cm}
                  >{\raggedright\arraybackslash}p{5.6cm}
                  >{\raggedright\arraybackslash}p{4.1cm}}
\caption{Interfaces entre los componentes del PMV}
\label{tab:interfaces}\\
\hline
\textbf{Componente} & \textbf{Operaciones de la interfaz} & \textbf{Implementaciones} \\
\hline
\endfirsthead
\caption[]{Interfaces entre los componentes del PMV (continuación)}\\
\hline
\textbf{Componente} & \textbf{Operaciones de la interfaz} & \textbf{Implementaciones} \\
\hline
\endhead
\hline
\endfoot
Proveedor de modelos & Generar una respuesta a partir de instrucciones e historial; analizar una imagen y devolver JSON conforme a un esquema & Gemini; GPT-4o \\
Codificadores & Representar consultas y documentos de texto; representar imágenes & multilingual-E5; CLIP \\
Recuperación & Devolver los productos o políticas de un negocio más cercanos a una consulta & Búsqueda exacta por similitud coseno en la base vectorial \\
Componente multimodal & Analizar una imagen y devolver su descripción, su representación visual y el consumo del modelo & Estrategias solo visual, solo descripción y fusión \\
Motor conversacional & Responder un mensaje (texto y, opcionalmente, imagen) de un negocio en una conversación y canal dados, y registrar sus métricas & Única \\
Canales & Enviar el mensaje de un cliente y recibir la respuesta & Chat web; API de mensajes en JSON, usada por el bot de Telegram y por la prueba de carga \\
\end{longtable}
\notatab{JSON = notación de objetos de JavaScript. La interfaz del canal es HTTP; las demás son interfaces internas de la aplicación.}{Elaboración propia.}
```

El bot de Telegram no invoca al motor directamente, sino a la API de mensajes, igual que cualquier otro canal. Así, el bot se ejecuta como un proceso liviano que no carga los modelos de representación, y la misma API permite generar conversaciones simultáneas en la prueba de carga. El bot identifica cada conversación mediante un código de autenticación de mensajes HMAC del identificador del chat (Krawczyk et al., 1997), de modo que la plataforma mantiene el contexto de cada cliente sin almacenar su identidad en Telegram (RC07).

### Modelo de despliegue propuesto

El PMV se despliega en un solo servidor mediante contenedores que se describen en un archivo de composición, lo que permite reproducir el entorno completo con una sola orden. La Figura~\ref{fig:despliegue} muestra sus tres contenedores: la aplicación web, que reúne el panel, los canales web, el motor conversacional y los modelos de representación; la base de datos PostgreSQL (PostgreSQL Global Development Group, 2023) con la extensión pgvector (Kane, 2021), que almacena el catálogo, las conversaciones, el registro de métricas y las representaciones vectoriales; y el bot de Telegram. Los modelos E5 y CLIP se ejecutan en el procesador del servidor, sin requerir una tarjeta gráfica, y se cargan al iniciar la aplicación para que la primera consulta no sufra la demora de su carga. La generación de respuestas y el análisis de imágenes se delegan a la API del proveedor del modelo multimodal, que se paga por consumo.

```latex
\begin{figure}[!htbp]
\centering
\caption{Modelo de despliegue del PMV}
\label{fig:despliegue}
\begin{tikzpicture}[
  font=\sffamily\scriptsize,
  every node/.append style={execute at begin node={\hyphenpenalty=10000\exhyphenpenalty=10000}},
  cont/.style={draw=black!70, fill=black!7, rounded corners=2pt, align=center,
               text width=31mm, minimum height=15mm, inner sep=2.5pt, line width=0.6pt},
  ext/.style={draw=black!60, dashed, rounded corners=2pt, align=center,
              text width=31mm, minimum height=9mm, inner sep=2pt},
  vol/.style={draw=black!60, fill=white, cylinder, shape border rotate=90, aspect=0.2,
              align=center, text width=22mm, minimum height=9mm, inner sep=1.5pt},
  actor/.style={align=center, text width=34mm, font=\sffamily\scriptsize\bfseries},
  doble/.style={{Stealth[length=1.6mm]}-{Stealth[length=1.6mm]}, line width=0.55pt, black!75}
]
\node[actor] (cliente) at (-4.4, 0) {Cliente en Telegram};
\node[actor] (navegador) at (0, 0) {Navegador del cliente y del microemprendedor};
\node[ext] (tg) at (-4.4, -1.5) {API de Telegram};
\node[ext] (llm) at (4.4, -1.5) {API del modelo multimodal};
\node[cont] (bot) at (-4.4, -3.7) {\textbf{Bot de Telegram}\\sondeo de mensajes};
\node[cont] (app) at (0, -3.7) {\textbf{Aplicación web}\\panel, chat web, API de mensajes, motor, E5 y CLIP};
\node[cont] (db) at (4.4, -3.7) {\textbf{Base de datos}\\PostgreSQL con pgvector};
\node[vol] (cache) at (-4.4, -5.6) {Modelos E5 y CLIP};
\node[vol] (medios) at (0, -5.6) {Fotografías};
\node[vol] (datos) at (4.4, -5.6) {Datos};
\begin{scope}[on background layer]
\node[draw=black!70, rounded corners=4pt, fit=(bot)(app)(db)(cache)(medios)(datos),
      inner xsep=3mm, inner ysep=5mm] (srv) {};
\end{scope}
\node[anchor=north west, font=\sffamily\scriptsize\bfseries] at (srv.north west) {Servidor del PMV (contenedores)};

\draw[doble] (cliente) -- (tg);
\draw[doble] (tg) -- (bot);
\draw[doble] (navegador) -- (app);
\draw[doble] (app.north east) -- (llm.south west);
\draw[doble] (bot) -- (app);
\draw[doble] (app) -- (db);
\draw[doble] (app) -- (medios);
\draw[doble] (db) -- (datos);
\draw[doble] (app.south west) -- (cache.north east);
\end{tikzpicture}
\notafig{Las flechas indican comunicación entre elementos; los recuadros con línea discontinua son servicios externos. Los volúmenes conservan los datos, las fotografías y los modelos descargados cuando los contenedores se reconstruyen.}{Elaboración propia.}
\end{figure}

```
### Desarrollo del PMV con Scrum Solo

El PMV se construyó en cinco sprints, siguiendo el marco de trabajo descrito en la sección~\ref{sec:metodologia}. La pila del producto se ordenó para contar desde el primer sprint con el registro de métricas, de modo que todas las respuestas del agente, desde la primera, registran los datos que alimentan los indicadores D1.3 y D1.5. La Tabla~\ref{tab:sprints} resume el objetivo y el incremento de cada sprint.

```latex
\begin{longtable}{>{\raggedright\arraybackslash}p{1.3cm}
                  >{\raggedright\arraybackslash}p{3.4cm}
                  >{\raggedright\arraybackslash}p{8.0cm}}
\caption{Sprints del desarrollo del PMV}
\label{tab:sprints}\\
\hline
\textbf{Sprint} & \textbf{Objetivo} & \textbf{Incremento} \\
\hline
\endfirsthead
\caption[]{Sprints del desarrollo del PMV (continuación)}\\
\hline
\textbf{Sprint} & \textbf{Objetivo} & \textbf{Incremento} \\
\hline
\endhead
\hline
\endfoot
0 & Base técnica y medición & Estructura de módulos, configuración versionada con huella, registro de métricas por respuesta, chat web e integración continua con pruebas automatizadas. \\
1 & Catálogo y RAG de texto & Modelo de datos del catálogo multinegocio, panel inicial, índice vectorial con E5 y respuestas con precio y stock vigentes. \\
2 & Componente multimodal & Análisis estructurado de imágenes, búsqueda por similitud visual con CLIP, estrategias de fusión con RRF, interruptor del componente y alta de productos desde una fotografía. \\
3 & PMV funcional completo & Cuentas de acceso, bot de Telegram y API de mensajes; panel completo y adaptable al móvil; adaptador para la familia GPT-4o; carga, validación y partición del corpus; arnés de evaluación con repeticiones y planillas de calificación. \\
4 & Instrumentos de medición & Cálculo del acuerdo entre evaluadores y de los indicadores D3, prueba de carga para D1.4 y cálculo del costo por conversación para D1.5. \\
\end{longtable}
\notatab{Cada incremento incluye sus pruebas automatizadas, que se ejecutan con cada cambio sobre SQLite y sobre PostgreSQL con pgvector.}{Elaboración propia.}
```

Durante el desarrollo, mientras se reunía el corpus M2, el arnés de evaluación se probó con un conjunto de consultas escritas sobre un catálogo ficticio de demostración. Ese conjunto sirve solo para verificar el funcionamiento de las herramientas y no interviene en la medición de los indicadores, que exige consultas reales, porque los datos generados fuera del comercio real se parecen poco a las conversaciones entre clientes y vendedores (Liu et al., 2023).

El arnés de evaluación ejecuta cada consulta del subconjunto elegido cinco veces, cada una en una conversación nueva, y resume el tiempo y el costo de las respuestas con su media, desviación estándar, mínimo y máximo. Además, exporta una planilla por evaluador para la calificación independiente de las respuestas. La partición del corpus aplica una semilla fija y se registra con la huella de los archivos de entrada y salida, y el arnés impide ejecutar más de una vez el subconjunto de evaluación, de modo que la evaluación final se realiza una sola vez con la versión final del PMV, como exige el protocolo de la sección~\ref{sec:metodologia}. La prueba de carga lanza conversaciones simultáneas en niveles crecientes por la API de mensajes; un nivel se considera atendido cuando todas sus conversaciones reciben todas sus respuestas sin error y en no más de 10~segundos, el criterio de D1.3 (Nielsen, 1993).


```latex
\iffalse
%==============================================================================
%  CAPITULO IV
%==============================================================================
\chapter{Análisis y discusión de resultados}

En este capítulo se presentan los resultados de la evaluación del artefacto y se discuten a la luz de los objetivos planteados y de los antecedentes revisados. Los resultados se organizan según las dimensiones de la Tabla~\ref{tab:operacionalizacion}: primero, los indicadores medidos en el PMV con el subconjunto de evaluación del corpus y con la prueba de carga (D1 y D3); luego, los de la prueba de usabilidad del panel de configuración (D2); y, por último, los de la evaluación de la arquitectura por el panel de expertos y mediante escenarios de calidad (D4).

%------------------------------------------------------------------------------
\section{Resultados de las pruebas del PMV}

\subsection{Arquitectura y eficiencia (D1)}



\subsection{Resolución de consultas y ganancia multimodal (D3)}



%------------------------------------------------------------------------------
\section{Resultados de la prueba de usabilidad (D2)}



%------------------------------------------------------------------------------
\section{Resultados de la evaluación del artefacto (D4)}

\subsection{Juicio de expertos}



\subsection{Escenarios de calidad y riesgos arquitectónicos}



%------------------------------------------------------------------------------
\section{Discusión de resultados}

\subsection{Cumplimiento de los criterios de validación}



\subsection{Contraste con los antecedentes revisados}



\subsection{Limitaciones del estudio}

La revisión de la literatura que sustenta los antecedentes no siguió un protocolo formal de revisión sistemática como PRISMA 2020 (Page et al., 2021), y la lectura del texto completo se limitó a los estudios más cercanos a la propuesta; por ello, los antecedentes no reúnen la totalidad de los 198 estudios elegibles.


%==============================================================================
%  CONCLUSIONES
%==============================================================================
\chapter*{CONCLUSIONES}
\addcontentsline{toc}{chapter}{CONCLUSIONES}



\begin{enumerate}[leftmargin=1.2cm,itemsep=8pt]
  \item Conclusión referida al objetivo específico 1 (arquitectura general de la plataforma).
  \item Conclusión referida al objetivo específico 2 (módulo de personalización sin código).
  \item Conclusión referida al objetivo específico 3 (componente multimodal de análisis de imágenes).
  \item Conclusión referida al objetivo específico 4 (validación del diseño).
  \item Conclusión general referida al objetivo general de la investigación.
\end{enumerate}

%==============================================================================
%  RECOMENDACIONES
%==============================================================================
\chapter*{RECOMENDACIONES}
\addcontentsline{toc}{chapter}{RECOMENDACIONES}



\begin{enumerate}[leftmargin=1.2cm,itemsep=8pt]
  \item Se recomienda que las investigaciones que continúen esta línea actualicen el estado del arte mediante una revisión sistemática que aplique la metodología PRISMA 2020 (Page et al., 2021), con evaluación de la calidad de los estudios y lectura del texto completo de todos los estudios elegibles.
  \item Recomendación 2.
  \item Recomendación 3.
\end{enumerate}

\fi

%==============================================================================
%  REFERENCIAS BIBLIOGRAFICAS
%==============================================================================
\chapter*{REFERENCIAS BIBLIOGRÁFICAS}
\addcontentsline{toc}{chapter}{REFERENCIAS BIBLIOGRÁFICAS}

\begin{referenciasapa}

Adamopoulou, E., y Moussiades, L. (2020). Chatbots: History, technology, and applications. \textit{Machine Learning with Applications, 2}, 100006. \url{https://doi.org/10.1016/j.mlwa.2020.100006}

Aiken, L. R. (1985). Three coefficients for analyzing the reliability and validity of ratings. \textit{Educational and Psychological Measurement, 45}(1), 131--142. \url{https://doi.org/10.1177/0013164485451012}

Balachandran, A., y Masum, M. (2025a). A multimodal framework for enhancing e-commerce information management using vision transformers and large language models. \textit{International Journal of Information Management Data Insights, 5}(1), 100355. \url{https://doi.org/10.1016/j.jjimei.2025.100355}

Balachandran, A., y Masum, M. (2025b). VisioRAG: A multimodal framework for enhancing recommendation system using vision transformers and RAG. En \textit{2025 IEEE Conference on Artificial Intelligence (CAI)}. IEEE. \url{https://doi.org/10.1109/CAI64502.2025.00025}

Baltrušaitis, T., Ahuja, C., y Morency, L.-P. (2019). Multimodal machine learning: A survey and taxonomy. \textit{IEEE Transactions on Pattern Analysis and Machine Intelligence, 41}(2), 423--443. \url{https://doi.org/10.1109/TPAMI.2018.2798607}

Braun, V., y Clarke, V. (2006). Using thematic analysis in psychology. \textit{Qualitative Research in Psychology, 3}(2), 77--101. \url{https://doi.org/10.1191/1478088706qp063oa}

Brooke, J. (1996). SUS: A ``quick and dirty'' usability scale. En P. W. Jordan, B. Thomas, B. A. Weerdmeester y I. L. McClelland (Eds.), \textit{Usability evaluation in industry} (pp. 189--194). Taylor \& Francis.

Brown, T. B., Mann, B., Ryder, N., Subbiah, M., Kaplan, J., Dhariwal, P., Neelakantan, A., Shyam, P., Sastry, G., Askell, A., y otros. (2020). Language models are few-shot learners. En \textit{Advances in Neural Information Processing Systems} (Vol. 33, pp. 1877--1901). \url{https://doi.org/10.48550/arXiv.2005.14165}

Business Empresarial. (2025, 18 de mayo). \textit{Las tres principales brechas tecnológicas que frenan a las MyPEs peruanas}. \url{https://www.businessempresarial.com.pe/las-tres-principales-brechas-tecnologicas-que-frenan-a-las-mypes-peruanas/}

Cámara Peruana de Comercio Electrónico (CAPECE). (2025). \textit{Observatorio Ecommerce Perú 2024--2025}. \url{https://www.capece.org.pe/observatorio-ecommerce/}

Cochran, W. G. (1977). \textit{Sampling techniques} (3.ª ed.). John Wiley \& Sons.

Cohen, J. (1960). A coefficient of agreement for nominal scales. \textit{Educational and Psychological Measurement, 20}(1), 37--46. \url{https://doi.org/10.1177/001316446002000104}

Congreso Constituyente Democrático. (1993). \textit{Constitución Política del Perú}. \url{https://www.congreso.gob.pe/Docs/files/documentos/constitucionparte1993-12-09-2017.pdf}

Congreso de la República del Perú. (2011, 3 de julio). \textit{Ley N.º 29733, Ley de Protección de Datos Personales}. Diario Oficial El Peruano.

Congreso de la República del Perú. (2013, 2 de julio). \textit{Ley N.º 30056, Ley que modifica diversas leyes para facilitar la inversión, impulsar el desarrollo productivo y el crecimiento empresarial}. Diario Oficial El Peruano.

Conrardy, A., Capozucca, A., y Cabot, J. (2026). A low-code approach for the automatic personalization of conversational agents. En \textit{Web Engineering: 26th International Conference, ICWE 2026} (Lecture Notes in Computer Science). Springer. \url{https://doi.org/10.1007/978-3-032-29372-5_4}

Cormack, G. V., Clarke, C. L. A., y Büttcher, S. (2009). Reciprocal rank fusion outperforms Condorcet and individual rank learning methods. En \textit{Proceedings of the 32nd International ACM SIGIR Conference on Research and Development in Information Retrieval (SIGIR '09)} (pp. 758--759). ACM. \url{https://doi.org/10.1145/1571941.1572114}

De la Torre Ganoza, R. J., y Reyes Herrera, A. (2023). \textit{Aplicación de reconocimiento de imágenes para productos en el sector retail} [Trabajo de investigación para optar el grado de bachiller en Ingeniería de Sistemas, Universidad Peruana de Ciencias Aplicadas]. Repositorio Académico UPC. \url{http://hdl.handle.net/10757/667951}

Deldjoo, Y., Nazary, F., Ramisa, A., McAuley, J., Pellegrini, G., Bellogín, A., y Di Noia, T. (2024). A review of modern fashion recommender systems. \textit{ACM Computing Surveys, 56}(4), Artículo 87, 1--37. \url{https://doi.org/10.1145/3624733}

Devlin, J., Chang, M.-W., Lee, K., y Toutanova, K. (2019). BERT: Pre-training of deep bidirectional transformers for language understanding. En \textit{Proceedings of the 2019 Conference of the North American Chapter of the Association for Computational Linguistics: Human Language Technologies (NAACL-HLT)} (pp. 4171--4186). \url{https://doi.org/10.18653/v1/N19-1423}

Dosovitskiy, A., Beyer, L., Kolesnikov, A., Weissenborn, D., Zhai, X., Unterthiner, T., Dehghani, M., Minderer, M., Heigold, G., Gelly, S., Uszkoreit, J., y Houlsby, N. (2021). An image is worth 16x16 words: Transformers for image recognition at scale. En \textit{International Conference on Learning Representations (ICLR 2021)}. \url{https://doi.org/10.48550/arXiv.2010.11929}

eBIZ Latin America. (2025, 30 de junio). \textit{El 80\% de peruanos usa redes sociales} (con datos de Statista). \url{https://ebiz.pe/noticias/el-80-de-peruanos-usa-redes-sociales/}

Escurra, L. M. (1988). Cuantificación de la validez de contenido por criterio de jueces. \textit{Revista de Psicología, 6}(1--2), 103--111. \url{https://doi.org/10.18800/psico.198801-02.008}

Fan, S., Wang, Y., Pang, X., Chen, L., Han, P., y Shang, S. (2023). UaMC: User-augmented conversation recommendation via multi-modal graph learning and context mining. \textit{World Wide Web, 26}(6), 4109--4129. \url{https://doi.org/10.1007/s11280-023-01219-2}

Gao, C., Lei, W., He, X., de Rijke, M., y Chua, T.-S. (2021). Advances and challenges in conversational recommender systems: A survey. \textit{AI Open, 2}, 100--126. \url{https://doi.org/10.1016/j.aiopen.2021.06.002}

Gao, Y., Xiong, Y., Gao, X., Jia, K., Pan, J., Bi, Y., Dai, Y., Sun, J., Wang, M., y Wang, H. (2023). \textit{Retrieval-augmented generation for large language models: A survey} (arXiv:2312.10997). arXiv. \url{https://doi.org/10.48550/arXiv.2312.10997}

Gemini Team. (2023). \textit{Gemini: A family of highly capable multimodal models} (arXiv:2312.11805). arXiv. \url{https://doi.org/10.48550/arXiv.2312.11805}

Guo, D., Sun, M., Jiang, Y., Liang, J., y Sanner, S. (2026). VOGUE: A multimodal dataset for conversational recommendation in fashion. En \textit{Proceedings of the 34th ACM Conference on User Modeling, Adaptation and Personalization (UMAP '26)} (pp. 310--318). ACM. \url{https://doi.org/10.1145/3774935.3806177}

He, K., Zhang, X., Ren, S., y Sun, J. (2016). Deep residual learning for image recognition. En \textit{Proceedings of the IEEE Conference on Computer Vision and Pattern Recognition (CVPR)} (pp. 770--778). \url{https://doi.org/10.1109/CVPR.2016.90}

Hernández-Sampieri, R., y Mendoza, C. P. (2018). \textit{Metodología de la investigación: Las rutas cuantitativa, cualitativa y mixta}. McGraw-Hill Interamericana Editores.

Hevner, A. R., March, S. T., Park, J., y Ram, S. (2004). Design science in information systems research. \textit{MIS Quarterly, 28}(1), 75--105. \url{https://doi.org/10.2307/25148625}

Huynh, V. T., Ho, T. T., Nguyen, N. M., Bui, N. Y., Dao, N. H., Nguyen, Q. T., y Ngo, H. T. (2025). Developing a RAG-based LLaMA chatbot for restaurant customer service. En \textit{2025 RIVF International Conference on Computing and Communication Technologies (RIVF)}. IEEE. \url{https://doi.org/10.1109/RIVF68649.2025.11365124}

International Organization for Standardization. (2016a). \textit{Systems and software engineering --- Systems and software quality requirements and evaluation (SQuaRE) --- Measurement of quality in use} (ISO/IEC 25022:2016). \url{https://www.iso.org/standard/35746.html}

International Organization for Standardization. (2016b). \textit{Systems and software engineering --- Systems and software quality requirements and evaluation (SQuaRE) --- Measurement of system and software product quality} (ISO/IEC 25023:2016). \url{https://www.iso.org/standard/35747.html}

Jadav, V. (2025). A multi-modal RAG and automated ingestion framework for real-time GenAI product search. En \textit{2025 International Conference on Computer and Applications (ICCA)}. IEEE. \url{https://doi.org/10.1109/ICCA66035.2025.11430893}

Jeon, H., Koide, S., Wang, Y., He, Z., y McAuley, J. (2025). Adapting large vision-language models to visually-aware conversational recommendation. En \textit{Proceedings of the 31st ACM SIGKDD Conference on Knowledge Discovery and Data Mining V.2 (KDD '25)} (pp. 1037--1048). ACM. \url{https://doi.org/10.1145/3711896.3736828}

Jurafsky, D., y Martin, J. H. (2026). \textit{Speech and language processing: An introduction to natural language processing, computational linguistics, and speech recognition with language models} (3.ª ed., manuscrito en línea). \url{https://web.stanford.edu/~jurafsky/slp3/}

Kane, A. (2021). \textit{pgvector: Open-source vector similarity search for Postgres} [Software]. GitHub. \url{https://github.com/pgvector/pgvector}

Kazman, R., Klein, M., y Clements, P. (2000). \textit{ATAM: Method for architecture evaluation} (Informe técnico CMU/SEI-2000-TR-004). Software Engineering Institute, Carnegie Mellon University.

Krawczyk, H., Bellare, M., y Canetti, R. (1997). \textit{HMAC: Keyed-hashing for message authentication} (RFC 2104). Internet Engineering Task Force. \url{https://doi.org/10.17487/RFC2104}

Landis, J. R., y Koch, G. G. (1977). The measurement of observer agreement for categorical data. \textit{Biometrics, 33}(1), 159--174. \url{https://doi.org/10.2307/2529310}

Laudon, K. C., y Traver, C. G. (2021). \textit{E-commerce 2021--2022: Business, technology, society} (17.ª ed.). Pearson.

LeCun, Y., Bengio, Y., y Hinton, G. (2015). Deep learning. \textit{Nature, 521}(7553), 436--444. \url{https://doi.org/10.1038/nature14539}

Lewis, P., Perez, E., Piktus, A., Petroni, F., Karpukhin, V., Goyal, N., Küttler, H., Lewis, M., Yih, W.-t., Rocktäschel, T., Riedel, S., y Kiela, D. (2020). Retrieval-augmented generation for knowledge-intensive NLP tasks. En \textit{Advances in Neural Information Processing Systems} (Vol. 33, pp. 9459--9474). \url{https://doi.org/10.48550/arXiv.2005.11401}

Li, S., Wong, K. W., Wang, G., y Duong, T.-T. (2025). A systematic review of multi-modal large language models on domain-specific applications. \textit{Artificial Intelligence Review, 58}(12), 383. \url{https://doi.org/10.1007/s10462-025-11398-1}

Liang, T.-P., y Turban, E. (2011). Introduction to the special issue social commerce: A research framework for social commerce. \textit{International Journal of Electronic Commerce, 16}(2), 5--14. \url{https://doi.org/10.2753/JEC1086-4415160201}

Lin, F. (2025). \textit{Vision language models: A survey of 26K papers} (arXiv:2510.09586). arXiv. \url{https://doi.org/10.48550/arXiv.2510.09586}

Little, J. D. C. (1961). A proof for the queuing formula: L = \(\lambda\)W. \textit{Operations Research, 9}(3), 383--387. \url{https://doi.org/10.1287/opre.9.3.383}

Liu, W.-D., y She, X.-S. (2024). Application of computer vision on e-commerce platforms and its impact on sales forecasting. \textit{Journal of Organizational and End User Computing, 36}(1), 1--20. \url{https://doi.org/10.4018/JOEUC.336848}

Liu, Y., Zhang, W., Dong, B., Fan, Y., Wang, H., Feng, F., Chen, Y., Zhuang, Z., Cui, H., Li, Y., y Che, W. (2023). U-NEED: A fine-grained dataset for user needs-centric e-commerce conversational recommendation. En \textit{Proceedings of the 46th International ACM SIGIR Conference on Research and Development in Information Retrieval (SIGIR '23)} (pp. 2723--2732). Association for Computing Machinery. \url{https://doi.org/10.1145/3539618.3591878}

Lupiyoadi, R., Pramesti, M., Ikhsan, R. B., Usman, L. H., Games, D., Kurniawan, y Fakhrorazi, A. (2025). Extending UTAUT with perceived intelligence for the adoption of artificial intelligence in MSMEs and startups in Indonesia: A multi-group analysis. \textit{Journal of Open Innovation: Technology, Market, and Complexity, 11}(4), 100673. \url{https://doi.org/10.1016/j.joitmc.2025.100673}

Lynn, M. R. (1986). Determination and quantification of content validity. \textit{Nursing Research, 35}(6), 382--386. \url{https://doi.org/10.1097/00006199-198611000-00017}

Malvin, Dylan, C., y Rangkuti, A. H. (2022). WhatsApp chatbot customer service using natural language processing and support vector machine. \textit{International Journal of Emerging Technology and Advanced Engineering, 12}(3), 130--136. \url{https://doi.org/10.46338/ijetae0322_15}

Ministerio de la Producción --- Programa Nacional Tu Empresa. (2020, 22 de junio). \textit{Produce presentó alianza estratégica que impulsará la digitalización de 100\,000 MYPE peruanas}. Plataforma del Estado Peruano. \url{https://www.gob.pe/institucion/produce/noticias/187854-produce-presento-alianza-estrategica-que-impulsara-digitalizacion-de-100-000-mypes-peruanas}

Ministerio de la Producción (PRODUCE). (2025). \textit{Las Mipyme en Cifras 2024}. Observatorio PRODUCEmpresarial. \url{https://www.gob.pe/institucion/produce/noticias/1299194-numero-de-mipyme-en-peru-ascendio-a-2-33-millones-al-cierre-del-2024-alcanzando-un-crecimiento-de-1-6}

Ministerio de Trabajo y Promoción del Empleo. (2026, 28 de setiembre). \textit{Decreto Supremo N.º 015-2026-TR, Decreto Supremo que incrementa la Remuneración Mínima Vital de los trabajadores sujetos al régimen laboral de la actividad privada}. Diario Oficial El Peruano. \url{https://busquedas.elperuano.pe/dispositivo/EX/2559163-1}

Nielsen, J. (1993). \textit{Usability engineering}. Academic Press.

OpenAI. (2024). \textit{GPT-4o system card} (arXiv:2410.21276). arXiv. \url{https://doi.org/10.48550/arXiv.2410.21276}

Ouyang, S., Zhang, J. M., Harman, M., y Wang, M. (2025). An empirical study of the non-determinism of ChatGPT in code generation. \textit{ACM Transactions on Software Engineering and Methodology, 34}(2), 1--28. \url{https://doi.org/10.1145/3697010}

Pagotto, T., Fabri, J. A., Lerario, A., y Gonçalves, J. A. (2016). Scrum solo: Software process for individual development. En \textit{2016 11th Iberian Conference on Information Systems and Technologies (CISTI)} (pp. 1--6). IEEE. \url{https://doi.org/10.1109/CISTI.2016.7521555}

Page, M. J., McKenzie, J. E., Bossuyt, P. M., Boutron, I., Hoffmann, T. C., Mulrow, C. D., Shamseer, L., Tetzlaff, J. M., Akl, E. A., Brennan, S. E., y otros. (2021). The PRISMA 2020 statement: An updated guideline for reporting systematic reviews. \textit{BMJ, 372}, n71. \url{https://doi.org/10.1136/bmj.n71}

Percival, C., y Josefsson, S. (2016). \textit{The scrypt password-based key derivation function} (RFC 7914). Internet Engineering Task Force. \url{https://doi.org/10.17487/RFC7914}

PostgreSQL Global Development Group. (2023). \textit{PostgreSQL} (Versión 16) [Software]. \url{https://www.postgresql.org}

Programa de las Naciones Unidas para el Desarrollo --- PNUD Perú. (2024). \textit{La transformación digital de las MYPES es clave para impulsar la competitividad y la sostenibilidad en mercados globales}. \url{https://www.undp.org/es/peru/noticias/la-transformacion-digital-de-las-mypes-es-clave-para-impulsar-la-competitividad-y-la-sostenibilidad-en-mercados-globales}

Quiles, Á., Guerra, E., y de Lara, J. (2026). An intelligent low-code platform for building task-oriented LLM-based chatbots. \textit{Journal of Computer Languages, 87}, 101401. \url{https://doi.org/10.1016/j.cola.2026.101401}

Radford, A., Kim, J. W., Hallacy, C., Ramesh, A., Goh, G., Agarwal, S., Sastry, G., Askell, A., Mishkin, P., Clark, J., Krueger, G., y Sutskever, I. (2021). Learning transferable visual models from natural language supervision. En \textit{Proceedings of the 38th International Conference on Machine Learning (ICML)} (Vol. 139, pp. 8748--8763). PMLR. \url{https://doi.org/10.48550/arXiv.2103.00020}

Raschka, S. (2018). \textit{Model evaluation, model selection, and algorithm selection in machine learning} (arXiv:1811.12808). arXiv. \url{https://doi.org/10.48550/arXiv.1811.12808}

Ricci, F., Rokach, L., y Shapira, B. (Eds.). (2022). \textit{Recommender systems handbook} (3.ª ed.). Springer. \url{https://doi.org/10.1007/978-1-0716-2197-4}

Ries, E. (2011). \textit{The lean startup: How today's entrepreneurs use continuous innovation to create radically successful businesses}. Crown Business.

Rizomyliotis, I., Kastanakis, M. N., Giovanis, A., Konstantoulaki, K., y Kostopoulos, I. (2022). ``How mAy I help you today?'' The use of AI chatbots in small family businesses and the moderating role of customer affective commitment. \textit{Journal of Business Research, 153}, 329--340. \url{https://doi.org/10.1016/j.jbusres.2022.08.035}

Rudd, J., Stern, K., y Isensee, S. (1996). Low vs. high-fidelity prototyping debate. \textit{Interactions, 3}(1), 76--85. \url{https://doi.org/10.1145/223500.223514}

Salim, M. S., Hossain, S. I., Jalal, T., Bose, D. K., y Basher, M. J. I. (2025). LLM based QA chatbot builder: A generative AI-based chatbot builder for question answering. \textit{SoftwareX, 29}, 102029. \url{https://doi.org/10.1016/j.softx.2024.102029}

Sauro, J., y Lewis, J. R. (2016). \textit{Quantifying the user experience: Practical statistics for user research} (2.ª ed.). Morgan Kaufmann.

Schwaber, K., y Sutherland, J. (2020). \textit{The Scrum Guide: The definitive guide to Scrum: The rules of the game}. Scrum.org. \url{https://scrumguides.org/scrum-guide.html}

Shirkhani, S., Mokayed, H., Saini, R., y Chai, H. Y. (2023). Study of AI-driven fashion recommender systems. \textit{SN Computer Science, 4}(5), 514. \url{https://doi.org/10.1007/s42979-023-01932-9}

Sidlauskiene, J., Joye, Y., y Auruskeviciene, V. (2023). AI-based chatbots in conversational commerce and their effects on product and price perceptions. \textit{Electronic Markets, 33}, 24. \url{https://doi.org/10.1007/s12525-023-00633-8}

Su, H., Du, W., Wang, X., y Nguyen, C.-T. (2024). Sample efficiency matters: Training multimodal conversational recommendation systems in a small data setting. En \textit{Proceedings of the 32nd ACM International Conference on Multimedia (MM '24)} (pp. 2223--2232). ACM. \url{https://doi.org/10.1145/3664647.3681217}

Sundberg, L., y Holmström, J. (2023). Democratizing artificial intelligence: How no-code AI can leverage machine learning operations. \textit{Business Horizons, 66}(6), 777--788. \url{https://doi.org/10.1016/j.bushor.2023.04.003}

Szeliski, R. (2022). \textit{Computer vision: Algorithms and applications} (2.ª ed.). Springer. \url{https://doi.org/10.1007/978-3-030-34372-9}

Vaswani, A., Shazeer, N., Parmar, N., Uszkoreit, J., Jones, L., Gomez, A. N., Kaiser, Ł., y Polosukhin, I. (2017). Attention is all you need. En \textit{Advances in Neural Information Processing Systems} (Vol. 30, pp. 5998--6008). \url{https://doi.org/10.48550/arXiv.1706.03762}

Venkatesh, V., Morris, M. G., Davis, G. B., y Davis, F. D. (2003). User acceptance of information technology: Toward a unified view. \textit{MIS Quarterly, 27}(3), 425--478. \url{https://doi.org/10.2307/30036540}

Vu, B., Barai, S., Chandna, S., y Jalali, M. (2026). An auditable no-code platform for building and evaluating hybrid conversational agents. \textit{Journal of Information and Telecommunication, 10}(3), 463--489. \url{https://doi.org/10.1080/24751839.2026.2623688}

Vy, H. N. T., Phat, N. T., Huy, N. H. M., Nhut, N. M., y Thuan, N. D. (2025). A dialogue-based multimodal retrieval framework for Vietnamese e-commerce RAG system. En \textit{2025 RIVF International Conference on Computing and Communication Technologies (RIVF)}. IEEE. \url{https://doi.org/10.1109/RIVF68649.2025.11365190}

Wang, L., Yang, N., Huang, X., Yang, L., Majumder, R., y Wei, F. (2024). \textit{Multilingual E5 text embeddings: A technical report} (arXiv:2402.05672). arXiv. \url{https://doi.org/10.48550/arXiv.2402.05672}

Wu, Y. (2024). \textit{Effective multi-modal conversational recommendation} [Tesis doctoral, University of Glasgow]. \url{https://doi.org/10.5525/gla.thesis.84149}

Xie, G. (2026). The impact of generative AI shopping assistants on e-commerce consumer motivation and behavior: Consumer-AI interaction design. \textit{International Journal of Information Management, 86}, 102983. \url{https://doi.org/10.1016/j.ijinfomgt.2025.102983}

Xie, J., Li, B., Fu, H., Gao, C., Xu, Z., y Han, F. (2026). Securing LLM-as-a-Service for small businesses: An industry case study of a distributed chatbot deployment platform. En \textit{Proceedings of the 2026 Australasian Information Security Conference (AISC '26)} (pp. 86--91). ACM. \url{https://doi.org/10.1145/3793638.3793648}

Yang, R., Fu, M., Tantithamthavorn, C., Arora, C., Vandenhurk, L., y Chua, J. (2025). RAGVA: Engineering retrieval augmented generation-based virtual assistants in practice. \textit{Journal of Systems and Software, 226}, 112436. \url{https://doi.org/10.1016/j.jss.2025.112436}

Yin, S., Fu, C., Zhao, S., Li, K., Sun, X., Xu, T., y Chen, E. (2024). A survey on multimodal large language models. \textit{National Science Review, 11}(12), nwae403. \url{https://doi.org/10.1093/nsr/nwae403}

\end{referenciasapa}

\iffalse
%==============================================================================
%  ANEXOS
%==============================================================================
\chapter*{ANEXOS}
\addcontentsline{toc}{chapter}{ANEXOS}

\subsubsection*{Anexo A. Guía de entrevista a microemprendedores}


\subsubsection*{Anexo B. Ficha de registro y codificación de consultas}


\subsubsection*{Anexo C. Ficha de validación por juicio de expertos}


\subsubsection*{Anexo D. Escenarios de calidad y árbol de utilidad}


\subsubsection*{Anexo E. Cuestionario System Usability Scale (SUS)}


\subsubsection*{Anexo F. Prototipos de la interfaz del módulo de personalización}


\subsubsection*{Anexo G. Registro de la búsqueda y cadenas por base de datos}



\begingroup
\setstretch{1.0}\scriptsize
\setlength{\tabcolsep}{3pt}
\renewcommand{\arraystretch}{1.1}
\begin{longtable}{>{\raggedright\arraybackslash}p{1.55cm}
                  >{\raggedright\arraybackslash}p{0.95cm}
                  >{\raggedright\arraybackslash}p{7.55cm}
                  >{\raggedleft\arraybackslash}p{0.9cm}
                  >{\raggedleft\arraybackslash}p{0.9cm}
                  >{\raggedleft\arraybackslash}p{0.9cm}}
\caption{Registro de la búsqueda: cadenas exactas y resultados por base de datos}
\label{tab:registro_busqueda}\\
\hline
\rowcolor{encabezado}
\textbf{Base} & \textbf{ID} & \textbf{Cadena exacta} & \textbf{Brutos} & \textbf{Filtr.} & \textbf{Export.}\\
\hline
\endfirsthead
\caption[]{Registro de la búsqueda (continuación)}\\
\hline
\rowcolor{encabezado}
\textbf{Base} & \textbf{ID} & \textbf{Cadena exacta} & \textbf{Brutos} & \textbf{Filtr.} & \textbf{Export.}\\
\hline
\endhead
\hline
\endfoot
Scopus & Q1 & \texttt{TITLE-ABS-KEY ( ( \textquotedbl{}conversational recommend*\textquotedbl{} OR \textquotedbl{}interactive recommend*\textquotedbl{} OR \textquotedbl{}dialog-based recommend*\textquotedbl{} OR \textquotedbl{}conversational shopping\textquotedbl{} ) AND ( multimodal OR \textquotedbl{}multi-modal\textquotedbl{} OR visual OR image* ) ) AND PUBYEAR > 2020 AND PUBYEAR < 2027} & 82 & 59 & 59\\ \hline
Scopus & Q2 & \texttt{TITLE-ABS-KEY ( ( multimodal OR \textquotedbl{}multi-modal\textquotedbl{} OR \textquotedbl{}vision-language\textquotedbl{} OR \textquotedbl{}computer vision\textquotedbl{} OR \textquotedbl{}visual search\textquotedbl{} ) AND ( \textquotedbl{}product recommend*\textquotedbl{} OR \textquotedbl{}product retrieval\textquotedbl{} OR \textquotedbl{}product search\textquotedbl{} ) AND ( \textquotedbl{}e-commerce\textquotedbl{} OR ecommerce OR retail OR fashion ) ) AND PUBYEAR > 2020 AND PUBYEAR < 2027} & 161 & 142 & 142\\ \hline
Scopus & Q3 & \texttt{TITLE-ABS-KEY ( ( \textquotedbl{}retrieval-augmented generation\textquotedbl{} OR \textquotedbl{}retrieval augmented generation\textquotedbl{} ) AND ( chatbot* OR \textquotedbl{}virtual assistant*\textquotedbl{} OR \textquotedbl{}conversational agent*\textquotedbl{} OR \textquotedbl{}shopping assistant*\textquotedbl{} ) AND ( \textquotedbl{}e-commerce\textquotedbl{} OR ecommerce OR \textquotedbl{}customer service\textquotedbl{} OR \textquotedbl{}customer support\textquotedbl{} OR retail ) ) AND PUBYEAR > 2020 AND PUBYEAR < 2027} & 72 & 64 & 64\\ \hline
Scopus & Q4 (orig.) & \texttt{TITLE-ABS-KEY ( ( \textquotedbl{}artificial intelligence\textquotedbl{} OR \textquotedbl{}generative AI\textquotedbl{} OR chatbot* OR \textquotedbl{}conversational agent*\textquotedbl{} ) AND ( SMEs OR SME OR MSME* OR \textquotedbl{}small business*\textquotedbl{} OR \textquotedbl{}small and medium-sized enterprise*\textquotedbl{} OR microenterprise* OR \textquotedbl{}micro-enterprise*\textquotedbl{} ) AND ( adoption OR acceptance OR UTAUT OR \textquotedbl{}intention to use\textquotedbl{} ) ) AND PUBYEAR > 2020 AND PUBYEAR < 2027} & 956 & 768 & 0\\ \hline
Scopus & Q4b & \texttt{TITLE-ABS-KEY ( ( chatbot* OR \textquotedbl{}conversational agent*\textquotedbl{} OR \textquotedbl{}virtual assistant*\textquotedbl{} OR \textquotedbl{}generative AI\textquotedbl{} OR \textquotedbl{}generative artificial intelligence\textquotedbl{} OR \textquotedbl{}large language model*\textquotedbl{} OR ChatGPT ) AND ( SMEs OR SME OR MSME* OR \textquotedbl{}small business*\textquotedbl{} OR \textquotedbl{}small and medium-sized enterprise*\textquotedbl{} OR microenterprise* OR \textquotedbl{}micro-enterprise*\textquotedbl{} ) AND ( adoption OR acceptance OR UTAUT OR \textquotedbl{}intention to use\textquotedbl{} ) ) AND PUBYEAR > 2020 AND PUBYEAR < 2027} & 197 & 140 & 140\\ \hline
Scopus & Q5 (orig.) & \texttt{TITLE-ABS-KEY ( ( \textquotedbl{}no-code\textquotedbl{} OR \textquotedbl{}low-code\textquotedbl{} OR \textquotedbl{}end-user development\textquotedbl{} OR \textquotedbl{}chatbot builder*\textquotedbl{} OR \textquotedbl{}chatbot platform*\textquotedbl{} ) AND ( chatbot* OR \textquotedbl{}conversational agent*\textquotedbl{} OR \textquotedbl{}large language model*\textquotedbl{} OR LLM* ) ) AND PUBYEAR > 2020 AND PUBYEAR < 2027} & 542 & 466 & 0\\ \hline
Scopus & Q5b & \texttt{TITLE-ABS-KEY ( ( \textquotedbl{}no-code\textquotedbl{} OR \textquotedbl{}no code\textquotedbl{} OR \textquotedbl{}low-code\textquotedbl{} OR \textquotedbl{}low code\textquotedbl{} OR \textquotedbl{}end-user development\textquotedbl{} OR \textquotedbl{}chatbot builder*\textquotedbl{} OR \textquotedbl{}bot builder*\textquotedbl{} ) AND ( chatbot* OR \textquotedbl{}conversational agent*\textquotedbl{} OR \textquotedbl{}virtual assistant*\textquotedbl{} OR \textquotedbl{}large language model*\textquotedbl{} ) ) AND PUBYEAR > 2020 AND PUBYEAR < 2027} & 381 & 330 & 330\\ \hline
Scopus & Q6 & \texttt{TITLE-ABS-KEY ( ( \textquotedbl{}social commerce\textquotedbl{} OR \textquotedbl{}conversational commerce\textquotedbl{} OR WhatsApp OR Instagram ) AND ( chatbot* OR \textquotedbl{}conversational agent*\textquotedbl{} OR \textquotedbl{}artificial intelligence\textquotedbl{} ) AND ( SMEs OR SME OR MSME* OR \textquotedbl{}small business*\textquotedbl{} OR entrepreneur* OR microenterprise* ) ) AND PUBYEAR > 2020 AND PUBYEAR < 2027} & 23 & 17 & 17\\ \hline
Web of Science & Q1 & \texttt{TS=( ( \textquotedbl{}conversational recommend*\textquotedbl{} OR \textquotedbl{}interactive recommend*\textquotedbl{} OR \textquotedbl{}dialog-based recommend*\textquotedbl{} OR \textquotedbl{}conversational shopping\textquotedbl{} ) AND ( multimodal OR \textquotedbl{}multi-modal\textquotedbl{} OR visual OR image* ) )} & 26 & 18 & 18\\ \hline
Web of Science & Q2 & \texttt{TS=( ( multimodal OR \textquotedbl{}multi-modal\textquotedbl{} OR \textquotedbl{}vision-language\textquotedbl{} OR \textquotedbl{}computer vision\textquotedbl{} OR \textquotedbl{}visual search\textquotedbl{} ) AND ( \textquotedbl{}product recommend*\textquotedbl{} OR \textquotedbl{}product retrieval\textquotedbl{} OR \textquotedbl{}product search\textquotedbl{} ) AND ( \textquotedbl{}e-commerce\textquotedbl{} OR ecommerce OR retail OR fashion ) )} & 28 & 28 & 28\\ \hline
Web of Science & Q3 & \texttt{TS=( ( \textquotedbl{}retrieval-augmented generation\textquotedbl{} OR \textquotedbl{}retrieval augmented generation\textquotedbl{} ) AND ( chatbot* OR \textquotedbl{}virtual assistant*\textquotedbl{} OR \textquotedbl{}conversational agent*\textquotedbl{} OR \textquotedbl{}shopping assistant*\textquotedbl{} ) AND ( \textquotedbl{}e-commerce\textquotedbl{} OR ecommerce OR \textquotedbl{}customer service\textquotedbl{} OR \textquotedbl{}customer support\textquotedbl{} OR retail ) )} & 5 & 5 & 5\\ \hline
Web of Science & Q4 (orig.) & \texttt{TS=( ( \textquotedbl{}artificial intelligence\textquotedbl{} OR \textquotedbl{}generative AI\textquotedbl{} OR chatbot* OR \textquotedbl{}conversational agent*\textquotedbl{} ) AND ( SMEs OR SME OR MSME* OR \textquotedbl{}small business*\textquotedbl{} OR \textquotedbl{}small and medium-sized enterprise*\textquotedbl{} OR microenterprise* OR \textquotedbl{}micro-enterprise*\textquotedbl{} ) AND ( adoption OR acceptance OR UTAUT OR \textquotedbl{}intention to use\textquotedbl{} ) )} & 437 & 437 & 0\\ \hline
Web of Science & Q4b & \texttt{TS=( ( chatbot* OR \textquotedbl{}conversational agent*\textquotedbl{} OR \textquotedbl{}virtual assistant*\textquotedbl{} OR \textquotedbl{}generative AI\textquotedbl{} OR \textquotedbl{}generative artificial intelligence\textquotedbl{} OR \textquotedbl{}large language model*\textquotedbl{} OR ChatGPT ) AND ( SMEs OR SME OR MSME* OR \textquotedbl{}small business*\textquotedbl{} OR \textquotedbl{}small and medium-sized enterprise*\textquotedbl{} OR microenterprise* OR \textquotedbl{}micro-enterprise*\textquotedbl{} ) AND ( adoption OR acceptance OR UTAUT OR \textquotedbl{}intention to use\textquotedbl{} ) )} & 78 & 78 & 78\\ \hline
Web of Science & Q5 (orig.) & \texttt{TS=( ( \textquotedbl{}no-code\textquotedbl{} OR \textquotedbl{}low-code\textquotedbl{} OR \textquotedbl{}end-user development\textquotedbl{} OR \textquotedbl{}chatbot builder*\textquotedbl{} OR \textquotedbl{}chatbot platform*\textquotedbl{} ) AND ( chatbot* OR \textquotedbl{}conversational agent*\textquotedbl{} OR \textquotedbl{}large language model*\textquotedbl{} OR LLM* ) )} & 149 & 149 & 0\\ \hline
Web of Science & Q5b & \texttt{TS=( ( \textquotedbl{}no-code\textquotedbl{} OR \textquotedbl{}no code\textquotedbl{} OR \textquotedbl{}low-code\textquotedbl{} OR \textquotedbl{}low code\textquotedbl{} OR \textquotedbl{}end-user development\textquotedbl{} OR \textquotedbl{}chatbot builder*\textquotedbl{} OR \textquotedbl{}bot builder*\textquotedbl{} ) AND ( chatbot* OR \textquotedbl{}conversational agent*\textquotedbl{} OR \textquotedbl{}virtual assistant*\textquotedbl{} OR \textquotedbl{}large language model*\textquotedbl{} ) )} & 93 & 91 & 91\\ \hline
Web of Science & Q6 & \texttt{TS=( ( \textquotedbl{}social commerce\textquotedbl{} OR \textquotedbl{}conversational commerce\textquotedbl{} OR WhatsApp OR Instagram ) AND ( chatbot* OR \textquotedbl{}conversational agent*\textquotedbl{} OR \textquotedbl{}artificial intelligence\textquotedbl{} ) AND ( SMEs OR SME OR MSME* OR \textquotedbl{}small business*\textquotedbl{} OR entrepreneur* OR microenterprise* ) )} & 3 & 3 & 3\\ \hline
IEEE Xplore & Q1 & \texttt{(\textquotedbl{}conversational recommendation\textquotedbl{} OR \textquotedbl{}conversational recommender\textquotedbl{} OR \textquotedbl{}interactive recommendation\textquotedbl{} OR \textquotedbl{}dialog-based recommendation\textquotedbl{}) AND (multimodal OR \textquotedbl{}multi-modal\textquotedbl{} OR visual OR image)} & 12 & 10 & 10\\ \hline
IEEE Xplore & Q2 & \texttt{(multimodal OR \textquotedbl{}multi-modal\textquotedbl{} OR \textquotedbl{}vision-language\textquotedbl{} OR \textquotedbl{}computer vision\textquotedbl{} OR \textquotedbl{}visual search\textquotedbl{}) AND (\textquotedbl{}product recommendation\textquotedbl{} OR \textquotedbl{}product retrieval\textquotedbl{} OR \textquotedbl{}product search\textquotedbl{}) AND (\textquotedbl{}e-commerce\textquotedbl{} OR retail OR fashion)} & 54 & 45 & 45\\ \hline
IEEE Xplore & Q3 & \texttt{(\textquotedbl{}retrieval-augmented generation\textquotedbl{} OR \textquotedbl{}retrieval augmented generation\textquotedbl{}) AND (chatbot OR \textquotedbl{}virtual assistant\textquotedbl{} OR \textquotedbl{}conversational agent\textquotedbl{} OR \textquotedbl{}shopping assistant\textquotedbl{}) AND (\textquotedbl{}e-commerce\textquotedbl{} OR \textquotedbl{}customer service\textquotedbl{} OR \textquotedbl{}customer support\textquotedbl{} OR retail)} & 74 & 68 & 68\\ \hline
IEEE Xplore & Q4 (orig.) & \texttt{(\textquotedbl{}artificial intelligence\textquotedbl{} OR \textquotedbl{}generative AI\textquotedbl{} OR chatbot) AND (SMEs OR MSMEs OR \textquotedbl{}small business\textquotedbl{} OR \textquotedbl{}small and medium enterprises\textquotedbl{} OR microenterprise) AND (adoption OR acceptance OR UTAUT)} & 239 & 213 & 0\\ \hline
IEEE Xplore & Q4b & \texttt{(chatbot OR \textquotedbl{}conversational agent\textquotedbl{} OR \textquotedbl{}virtual assistant\textquotedbl{} OR \textquotedbl{}generative AI\textquotedbl{} OR \textquotedbl{}large language model\textquotedbl{} OR ChatGPT) AND (SMEs OR MSMEs OR \textquotedbl{}small business\textquotedbl{} OR \textquotedbl{}small and medium enterprises\textquotedbl{} OR microenterprise) AND (adoption OR acceptance OR UTAUT)} & 47 & 40 & 25\\ \hline
IEEE Xplore & Q5 (orig.) & \texttt{(\textquotedbl{}no-code\textquotedbl{} OR \textquotedbl{}low-code\textquotedbl{} OR \textquotedbl{}end-user development\textquotedbl{} OR \textquotedbl{}chatbot builder\textquotedbl{} OR \textquotedbl{}chatbot platform\textquotedbl{}) AND (chatbot OR \textquotedbl{}conversational agent\textquotedbl{} OR \textquotedbl{}large language model\textquotedbl{})} & 90 & 69 & 0\\ \hline
IEEE Xplore & Q5b & \texttt{(\textquotedbl{}no-code\textquotedbl{} OR \textquotedbl{}no code\textquotedbl{} OR \textquotedbl{}low-code\textquotedbl{} OR \textquotedbl{}low code\textquotedbl{} OR \textquotedbl{}end-user development\textquotedbl{} OR \textquotedbl{}chatbot builder\textquotedbl{}) AND (chatbot OR \textquotedbl{}conversational agent\textquotedbl{} OR \textquotedbl{}virtual assistant\textquotedbl{} OR \textquotedbl{}large language model\textquotedbl{})} & 70 & 50 & 25\\ \hline
IEEE Xplore & Q6 & \texttt{(\textquotedbl{}social commerce\textquotedbl{} OR \textquotedbl{}conversational commerce\textquotedbl{} OR WhatsApp OR Instagram) AND (chatbot OR \textquotedbl{}conversational agent\textquotedbl{} OR \textquotedbl{}artificial intelligence\textquotedbl{}) AND (SMEs OR MSMEs OR \textquotedbl{}small business\textquotedbl{} OR entrepreneurs)} & 4 & 4 & 4\\ \hline
SpringerLink & Q1 & \texttt{(\textquotedbl{}conversational recommendation\textquotedbl{} OR \textquotedbl{}conversational recommender\textquotedbl{} OR \textquotedbl{}interactive recommendation\textquotedbl{}) AND (multimodal OR image)} & 236 & 83 & 83\\ \hline
SpringerLink & Q2 & \texttt{(multimodal OR \textquotedbl{}computer vision\textquotedbl{} OR \textquotedbl{}visual search\textquotedbl{}) AND (\textquotedbl{}product recommendation\textquotedbl{} OR \textquotedbl{}product retrieval\textquotedbl{}) AND (\textquotedbl{}e-commerce\textquotedbl{} OR fashion)} & 338 & 108 & 108\\ \hline
SpringerLink & Q3 & \texttt{\textquotedbl{}retrieval-augmented generation\textquotedbl{} AND (chatbot OR \textquotedbl{}virtual assistant\textquotedbl{} OR \textquotedbl{}conversational agent\textquotedbl{}) AND (\textquotedbl{}e-commerce\textquotedbl{} OR \textquotedbl{}customer service\textquotedbl{})} & 354 & 104 & 104\\ \hline
SpringerLink & Q4 (orig.) & \texttt{(\textquotedbl{}artificial intelligence\textquotedbl{} OR chatbot) AND (SMEs OR MSMEs OR \textquotedbl{}small business\textquotedbl{}) AND (adoption OR UTAUT)} & 7\,327 & 603 & 0\\ \hline
SpringerLink & Q4b & \texttt{(chatbot OR \textquotedbl{}conversational agent\textquotedbl{} OR \textquotedbl{}generative AI\textquotedbl{} OR \textquotedbl{}large language model\textquotedbl{}) AND (SMEs OR MSMEs OR \textquotedbl{}small business\textquotedbl{}) AND (adoption OR UTAUT)} & 1\,156 & 174 & 174\\ \hline
SpringerLink & Q5 (orig.) & \texttt{(\textquotedbl{}no-code\textquotedbl{} OR \textquotedbl{}low-code\textquotedbl{}) AND (chatbot OR \textquotedbl{}conversational agent\textquotedbl{} OR \textquotedbl{}large language model\textquotedbl{})} & 647 & 173 & 0\\ \hline
SpringerLink & Q5b & \texttt{(\textquotedbl{}no-code\textquotedbl{} OR \textquotedbl{}low-code\textquotedbl{} OR \textquotedbl{}chatbot builder\textquotedbl{}) AND (chatbot OR \textquotedbl{}conversational agent\textquotedbl{} OR \textquotedbl{}large language model\textquotedbl{})} & 676 & 182 & 182\\ \hline
SpringerLink & Q6 & \texttt{(\textquotedbl{}social commerce\textquotedbl{} OR \textquotedbl{}conversational commerce\textquotedbl{} OR WhatsApp) AND (chatbot OR \textquotedbl{}artificial intelligence\textquotedbl{}) AND (SMEs OR \textquotedbl{}small business\textquotedbl{})} & 448 & 25 & 25\\ \hline
\end{longtable}
\endgroup
\vspace{-6pt}
\notatab{Brutos = resultados antes de aplicar filtros; Filtr. = resultados tras los filtros; Export. = registros que pasaron a la depuración. Las consultas Q4 y Q5 originales se reemplazaron por Q4b y Q5b por su amplitud, por lo que sus registros no se exportaron a la depuración. En IEEE Xplore, Q4b y Q5b se exportaron parcialmente.}{Elaboración propia.}

\fi

\end{document}
```