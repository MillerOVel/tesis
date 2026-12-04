<!-- TESIS: archivo generado desde main.tex. Editar solo la prosa; no modificar los bloques ```latex ni las marcas {#...} y <!-- ... -->. -->

```latex
%==============================================================================
%  TESIS - UNIVERSIDAD NACIONAL DE INGENIERIA - FIIS
%  "Diseño y Validación de una Plataforma para la Creación de Agentes Conversacionales de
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
  % Símbolos de los comentarios del código fuente (Anexo H)
  \DeclareUnicodeCharacter{03BA}{\ensuremath{\kappa}}
  \DeclareUnicodeCharacter{03BB}{\ensuremath{\lambda}}
  \DeclareUnicodeCharacter{03A3}{\ensuremath{\Sigma}}
  \DeclareUnicodeCharacter{2212}{\ensuremath{-}}
  \DeclareUnicodeCharacter{2192}{\ensuremath{\rightarrow}}
  \DeclareUnicodeCharacter{2081}{\ensuremath{_1}}
  \DeclareUnicodeCharacter{2082}{\ensuremath{_2}}
  \DeclareUnicodeCharacter{2091}{\ensuremath{_e}}
  \DeclareUnicodeCharacter{2092}{\ensuremath{_o}}
  \DeclareUnicodeCharacter{2096}{\ensuremath{_k}}
  \usepackage[T1]{fontenc}
  \usepackage{helvet}                    % Helvetica ~ Arial
  \renewcommand{\familydefault}{\sfdefault}
\else
  \usepackage{fontspec}
  \setmainfont{Arial}
\fi

\usepackage[english,spanish,es-tabla,es-nodecimaldot,es-lcroman]{babel}  % es-lcroman: páginas preliminares en ii, iii (guía de carátula)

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
\usetikzlibrary{positioning,arrows.meta,shapes.geometric,shapes.multipart,decorations.pathreplacing,calc,fit,backgrounds,babel}
% Pictogramas y colores de capa de los diagramas de arquitectura (Capítulo III)
%---------------------------------------------- Pictogramas de los diagramas (Capitulo III)
% Uso: \pic at (x,y) {usuario}; con color opcional: \pic {bd=capadatos!70!black};
\definecolor{capausuarios}{RGB}{241,242,245}
\definecolor{capacanales}{RGB}{226,236,250}
\definecolor{capaaplicacion}{RGB}{234,231,252}
\definecolor{capaia}{RGB}{252,240,222}
\definecolor{capadatos}{RGB}{225,243,233}
\definecolor{capaexterna}{RGB}{246,246,246}
\definecolor{guinda}{RGB}{122,28,44}
\definecolor{tinta}{RGB}{52,58,72}
\tikzset{
  pics/usuario/.style={code={
    \fill[#1] (0,0.17) circle (0.11);
    \fill[#1] (-0.2,-0.2) .. controls (-0.2,0.06) and (0.2,0.06) .. (0.2,-0.2) -- cycle;}},
  pics/usuario/.default=tinta,
  pics/navegador/.style={code={
    \draw[#1, line width=0.7pt, fill=white, rounded corners=1.2pt] (-0.27,-0.2) rectangle (0.27,0.2);
    \fill[#1] (-0.27,0.1) rectangle (0.27,0.2);
    \foreach \x in {-0.21,-0.15,-0.09} \fill[white] (\x,0.15) circle (0.018);
    \draw[#1!60, line width=0.6pt] (-0.18,0.01) -- (0.18,0.01) (-0.18,-0.08) -- (0.08,-0.08);}},
  pics/navegador/.default=tinta,
  pics/telefono/.style={code={
    \draw[#1, line width=0.7pt, fill=white, rounded corners=2pt] (-0.14,-0.24) rectangle (0.14,0.24);
    \fill[#1] (0,-0.19) circle (0.02);
    \draw[#1!60, line width=0.5pt] (-0.08,0.13) -- (0.08,0.13) (-0.08,0.05) -- (0.05,0.05);}},
  pics/telefono/.default=tinta,
  pics/avion/.style={code={
    \fill[#1] (-0.26,0.0) -- (0.27,0.21) -- (0.12,-0.21) -- (0.01,-0.04) -- cycle;
    \draw[white, line width=0.6pt] (0.01,-0.04) -- (0.27,0.21);
    \fill[#1!70!black] (0.01,-0.04) -- (0.0,-0.18) -- (0.07,-0.09) -- cycle;}},
  pics/avion/.default=tinta,
  pics/api/.style={code={
    \node[text=#1, font=\sffamily\bfseries\large, inner sep=0pt] at (0,0) {\{\,\}};}},
  pics/api/.default=tinta,
  pics/panel/.style={code={
    \draw[#1, line width=0.7pt, fill=white, rounded corners=1.2pt] (-0.27,-0.2) rectangle (0.27,0.2);
    \fill[#1!25] (-0.27,-0.2) rectangle (-0.12,0.2);
    \foreach \y in {0.09,-0.01,-0.11} {\draw[#1!55, line width=0.6pt] (-0.06,\y) -- (0.2,\y); \fill[#1] (0.06+\y*0.4,\y) circle (0.03);}}},
  pics/panel/.default=tinta,
  pics/burbuja/.style={code={
    \fill[#1, rounded corners=2pt] (-0.25,-0.12) rectangle (0.25,0.2);
    \fill[#1] (-0.15,-0.12) -- (-0.2,-0.24) -- (-0.04,-0.12) -- cycle;
    \foreach \x in {-0.1,0,0.1} \fill[white] (\x,0.04) circle (0.025);}},
  pics/burbuja/.default=tinta,
  pics/campana/.style={code={
    \fill[#1] (-0.2,-0.1) -- (-0.15,-0.04) -- (-0.15,0.08) arc (180:0:0.15) -- (0.15,-0.04) -- (0.2,-0.1) -- cycle;
    \fill[#1] (0,-0.15) circle (0.05);
    \fill[#1] (0,0.25) circle (0.035);}},
  pics/campana/.default=tinta,
  pics/etiqueta/.style={code={
    \fill[#1, rounded corners=1pt] (-0.24,-0.13) -- (0.12,-0.13) -- (0.25,0) -- (0.12,0.13) -- (-0.24,0.13) -- cycle;
    \fill[white] (0.11,0) circle (0.035);}},
  pics/etiqueta/.default=tinta,
  pics/candado/.style={code={
    \draw[#1, line width=1.1pt] (-0.1,0.02) -- (-0.1,0.1) arc (180:0:0.1) -- (0.1,0.02);
    \fill[#1, rounded corners=1pt] (-0.17,-0.2) rectangle (0.17,0.04);
    \fill[white] (0,-0.08) circle (0.03);}},
  pics/candado/.default=tinta,
  pics/barras/.style={code={
    \fill[#1] (-0.2,-0.18) rectangle (-0.1,0.0) (-0.05,-0.18) rectangle (0.05,0.16) (0.1,-0.18) rectangle (0.2,0.06);
    \draw[#1, line width=0.6pt] (-0.25,-0.18) -- (0.25,-0.18);}},
  pics/barras/.default=tinta,
  pics/red/.style={code={
    \foreach \a in {-0.12,0.12} \foreach \b in {-0.18,0,0.18} \draw[#1!55, line width=0.4pt] (-0.24,\a) -- (0,\b);
    \foreach \b in {-0.18,0,0.18} \draw[#1!55, line width=0.4pt] (0,\b) -- (0.24,0);
    \foreach \p in {(-0.24,-0.12),(-0.24,0.12),(0,-0.18),(0,0),(0,0.18),(0.24,0)} \fill[#1] \p circle (0.045);}},
  pics/red/.default=tinta,
  pics/ojo/.style={code={
    \draw[#1, line width=0.9pt, fill=white] (-0.27,0) .. controls (-0.1,0.19) and (0.1,0.19) .. (0.27,0) .. controls (0.1,-0.19) and (-0.1,-0.19) .. cycle;
    \fill[#1] (0,0) circle (0.085); \fill[white] (0.03,0.03) circle (0.02);}},
  pics/ojo/.default=tinta,
  pics/foto/.style={code={
    \draw[#1, line width=0.7pt, fill=white, rounded corners=1pt] (-0.25,-0.19) rectangle (0.25,0.19);
    \fill[#1!70] (-0.21,-0.15) -- (-0.05,0.04) -- (0.05,-0.06) -- (0.11,0.0) -- (0.21,-0.15) -- cycle;
    \fill[#1!70] (0.12,0.1) circle (0.04);}},
  pics/foto/.default=tinta,
  pics/vector/.style={code={
    \foreach \i/\t in {0/80,1/35,2/60,3/15,4/45} \fill[#1!\t] (-0.25+\i*0.1,-0.07) rectangle ++(0.09,0.14);
    \draw[#1, line width=0.4pt] (-0.25,-0.07) rectangle (0.25,0.07);}},
  pics/vector/.default=tinta,
  pics/bd/.style={code={
    \fill[#1!18] (-0.2,-0.17) rectangle (0.2,0.17);
    \fill[#1!18] (0,-0.17) ellipse (0.2 and 0.06);
    \draw[#1, line width=0.7pt] (-0.2,0.17) -- (-0.2,-0.17) arc (180:360:0.2 and 0.06) -- (0.2,0.17);
    \draw[#1, line width=0.7pt, fill=#1!8] (0,0.17) ellipse (0.2 and 0.06);
    \draw[#1, line width=0.5pt] (-0.2,0.0) arc (180:360:0.2 and 0.06);}},
  pics/bd/.default=tinta,
  pics/documento/.style={code={
    \draw[#1, line width=0.7pt, fill=white] (-0.16,-0.21) -- (-0.16,0.21) -- (0.07,0.21) -- (0.16,0.12) -- (0.16,-0.21) -- cycle;
    \draw[#1, line width=0.6pt] (0.07,0.21) -- (0.07,0.12) -- (0.16,0.12);
    \foreach \y in {0.04,-0.04,-0.12} \draw[#1!60, line width=0.5pt] (-0.1,\y) -- (0.1,\y);}},
  pics/documento/.default=tinta,
  pics/carpeta/.style={code={
    \fill[#1!70] (-0.24,-0.16) -- (-0.24,0.16) -- (-0.08,0.16) -- (-0.03,0.1) -- (0.24,0.1) -- (0.24,-0.16) -- cycle;
    \fill[#1] (-0.24,-0.16) -- (-0.2,0.04) -- (0.27,0.04) -- (0.24,-0.16) -- cycle;}},
  pics/carpeta/.default=tinta,
  pics/nube/.style={code={
    \fill[#1] (-0.16,-0.1) circle (0.11) (0.0,0.02) circle (0.15) (0.16,-0.08) circle (0.12);
    \fill[#1] (-0.16,-0.21) rectangle (0.16,-0.08);}},
  pics/nube/.default=tinta,
  pics/contenedor/.style={code={
    \foreach \x in {-0.18,-0.06,0.06} \draw[#1, line width=0.6pt, fill=#1!15] (\x,0.0) rectangle ++(0.11,0.1);
    \foreach \x in {-0.12,0.0} \draw[#1, line width=0.6pt, fill=#1!15] (\x,0.1) rectangle ++(0.11,0.1);
    \fill[#1] (-0.26,-0.03) .. controls (-0.24,-0.2) and (0.2,-0.22) .. (0.27,-0.03) -- cycle;}},
  pics/contenedor/.default=tinta,
  pics/engranaje/.style={code={
    \fill[#1] (0,0) circle (0.15);
    \foreach \a in {0,45,...,315} \fill[#1, rotate=\a] (-0.04,0.13) rectangle (0.04,0.22);
    \fill[white] (0,0) circle (0.065);}},
  pics/engranaje/.default=tinta,
}
\usepackage{amsmath}
\usepackage{algpseudocode}
\algrenewcommand\algorithmicrequire{\textbf{Entrada:}}
\algrenewcommand\algorithmicensure{\textbf{Salida:}}
\algrenewcommand\algorithmicfor{\textbf{para}}
\algrenewcommand\algorithmicdo{\textbf{hacer}}
\algrenewcommand\algorithmicend{\textbf{fin}}
\algrenewcommand\algorithmicreturn{\textbf{devolver}}
\algrenewcommand{\algorithmiccomment}[1]{\hfill\textcolor{black!60}{$\triangleright$ #1}}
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
\counterwithout{equation}{chapter}
% Ancho de los números de página en los índices (más de 100 páginas)
\makeatletter\renewcommand{\@pnumwidth}{2.2em}\makeatother
% Separación entre filas de las tablas (las tablas con un valor propio lo conservan)
\renewcommand{\arraystretch}{1.35}
% Las páginas que solo tienen figuras o tablas empiezan arriba, no centradas.
\makeatletter
\setlength{\@fptop}{0pt}
\makeatother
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

%--------------------------------------------------- m) Encabezado de anexo (APA 7)
% Etiqueta y título en líneas separadas, centrados y en negrita.
% Uso: \anexo{A}{Título del anexo}
\newcommand{\anexo}[2]{%
  \par\phantomsection
  \addcontentsline{toc}{section}{Anexo #1. #2}%
  \begin{center}\setstretch{1.15}\bfseries ANEXO #1\\[4pt] #2\end{center}%
  \vspace{6pt}%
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
  \par\vspace{0.6\baselineskip}%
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
% Formato de la guía "Carátula Trabajo de Investigación y Evidencias APA" del aula virtual.
\begin{titlepage}
\thispagestyle{empty}
\centering
\setstretch{1.0}
\newcommand{\orcid}[1]{{\fontsize{12}{14}\selectfont\raisebox{-0.15em}{\includegraphics[height=0.95em]{figuras/orcid.png}}\,\href{https://orcid.org/#1}{\textcolor[RGB]{5,99,193}{\underline{#1}}}\par}}
\vspace*{-1.2cm}
{\fontsize{20}{30}\selectfont\bfseries UNIVERSIDAD NACIONAL DE INGENIERÍA\par}
{\fontsize{14}{21}\selectfont\bfseries FACULTAD DE INGENIERÍA INDUSTRIAL Y DE SISTEMAS\par}
\vspace{0.4cm}
\includegraphics[width=4.6cm]{escudo_uni.png}\par
\vspace{0.9cm}
{\fontsize{18}{27}\selectfont\bfseries TRABAJO DE INVESTIGACIÓN\par}
\vspace{0.6cm}
{\fontsize{14}{21}\selectfont\bfseries ``DISEÑO Y VALIDACIÓN DE UNA PLATAFORMA PARA LA CREACIÓN DE AGENTES CONVERSACIONALES DE VENTAS PERSONALIZADOS CON CAPACIDADES MULTIMODALES PARA MICROEMPRENDIMIENTOS EN REDES SOCIALES''\par}
\vspace{0.6cm}
{\fontsize{14}{21}\selectfont\bfseries PARA OBTENER EL GRADO DE BACHILLER EN CIENCIAS\\ CON MENCIÓN EN INGENIERÍA DE SISTEMAS.\par}
\vspace{0.1cm}
{\fontsize{12}{14}\selectfont\bfseries ELABORADO POR:\par}
\vspace{0.15cm}
{\fontsize{14}{21}\selectfont\bfseries MILLER JOAQUIN OBISPO VELASQUEZ\par}
\orcid{0009-0002-4504-5416}
\vspace{0.3cm}
{\fontsize{12}{14}\selectfont\bfseries ASESOR:\par}
\vspace{0.15cm}
{\fontsize{14}{21}\selectfont\bfseries DR. PAUL MILLER TOCTO INGA\par}
\orcid{0000-0002-8559-3719}
\vfill
{\fontsize{16}{19}\selectfont\bfseries LIMA -- PERÚ\par}
\vspace{0.2cm}
{\fontsize{16}{19}\selectfont\bfseries 2026\par}
\end{titlepage}

%---------------------------------------------------------- Cómo citar (pág. ii)
\pagenumbering{roman}
\setcounter{page}{2}
\thispagestyle{plain}
\vspace*{-0.5cm}
\begingroup
\setstretch{1.0}\fontsize{11}{14}\selectfont
\noindent\begin{tabular}{@{}>{\centering\arraybackslash}p{4.1cm}@{\hspace{0.4cm}}p{\dimexpr\textwidth-4.5cm\relax}@{}}
\hline
\rule{0pt}{13pt}Citar/How to cite & \rule{0pt}{13pt}Obispo Velasquez [1] \\[2pt]
\cline{1-1}
\rule{0pt}{13pt}Referencia/Reference\par\vspace{10pt}Estilo/Style:\par IEEE (2020)
 & \rule{0pt}{13pt}\hangindent=1cm\hangafter=1\makebox[1cm][l]{[1]}M. J. Obispo Velasquez, ``Diseño y validación de una plataforma para la creación de agentes conversacionales de ventas personalizados con capacidades multimodales para microemprendimientos en redes sociales'' [Trabajo de Investigación para Obtener el Grado de Bachiller]. Lima (Perú): Universidad Nacional de Ingeniería, Facultad de Ingeniería Industrial y de Sistemas, 2026. \\[4pt]
\hline
\end{tabular}

\vspace{0.9cm}
\noindent\begin{tabular}{@{}>{\centering\arraybackslash}p{4.1cm}@{\hspace{0.4cm}}p{\dimexpr\textwidth-4.5cm\relax}@{}}
\hline
\rule{0pt}{13pt}Citar/How to cite & \rule{0pt}{13pt}(Obispo Velasquez, 2026) \\[2pt]
\cline{1-1}
\rule{0pt}{13pt}Referencia/Reference\par\vspace{10pt}Estilo/Style:\par APA (7.ª ed.)
 & \rule{0pt}{13pt}\hangindent=1.27cm\hangafter=1 Obispo Velasquez, M. J. (2026). \textit{Diseño y validación de una plataforma para la creación de agentes conversacionales de ventas personalizados con capacidades multimodales para microemprendimientos en redes sociales} [Trabajo de investigación para obtener el grado de bachiller, Universidad Nacional de Ingeniería, Facultad de Ingeniería Industrial y de Sistemas]. Repositorio Institucional Cybertesis UNI. \\[4pt]
\hline
\end{tabular}
\endgroup
\clearpage

%==============================================================================
%  PAGINAS PRELIMINARES (numeracion romana, desde la pagina ii)
%==============================================================================

%------------------------------------------------------------------- Dedicatoria
\chapter*{DEDICATORIA}
\addcontentsline{toc}{chapter}{DEDICATORIA}
\vspace{2cm}
\begin{flushright}
\begin{minipage}{0.6\textwidth}
\itshape
A mis padres, por ser el cimiento silencioso sobre el que se apoya cada uno de mis pasos; porque, antes de que yo aprendiera a resolver problemas complejos, ellos ya resolvían el mundo para que yo pudiera estudiar.
\end{minipage}
\end{flushright}

%---------------------------------------------------------------- Agradecimiento
\chapter*{AGRADECIMIENTO}
\addcontentsline{toc}{chapter}{AGRADECIMIENTO}

A mis padres, Lidia y Gustavo, por su ejemplo diario de constancia, trabajo honesto y entrega, que guía mi vida desde mucho antes de iniciar esta etapa universitaria. Gracias por mantener su confianza en mí incluso en los días en que las dudas pesaban más que las certezas. Cada avance de estas páginas lleva la huella de su esfuerzo, y este logro es tan suyo como mío.

A Milagros, por caminar a mi lado durante los meses más exigentes de esta investigación y por ser un espacio de calma cuando el trabajo se volvía cuesta arriba. Sobre todo, gracias por tu compañía constante y por recordarme, en medio de las horas más intensas, el valor de mirar más allá de la pantalla.

A la Universidad Nacional de Ingeniería y a su Facultad de Ingeniería Industrial y de Sistemas, la casa de estudios donde forjé mi criterio, mi disciplina y la capacidad de enfrentar desafíos que al principio parecían inalcanzables.

Finalmente, agradezco a los amigos, compañeros y colegas que, con una conversación a tiempo, una idea compartida o una palabra de aliento, me dieron perspectiva y energía para llevar este trabajo a buen puerto.

%----------------------------------------------------------------------- Resumen
\chapter*{RESUMEN}
\addcontentsline{toc}{chapter}{RESUMEN}

Los microemprendimientos peruanos que venden por redes sociales responden a mano consultas que a menudo incluyen fotografías, y las herramientas de automatización disponibles son costosas, rígidas o no interpretan imágenes. El objetivo fue diseñar y validar una plataforma que permita a estos negocios crear, sin programar, agentes conversacionales de ventas personalizados que procesen texto e imágenes. La investigación, aplicada y de nivel propositivo, siguió el ciclo de construcción y evaluación de la ciencia del diseño y construyó un producto mínimo viable (PMV) con Scrum Solo. La plataforma integra un motor conversacional con generación aumentada por recuperación sobre el catálogo de cada negocio, un componente de visión que fusiona la búsqueda visual y la textual, y un panel de configuración sin código. Participaron cinco microemprendimientos de Lima, que aportaron un corpus de 500 consultas reales de preventa, y cinco expertos. En la evaluación, con 401 consultas ejecutadas cinco veces, el PMV resolvió sin intervención humana el 91.6\,\% de las consultas y el 91.6\,\% de las que traían una imagen, 13.1 puntos porcentuales más que sin el componente de visión; respondió en 1.80 s de media, atendió 8.67 conversaciones simultáneas y costó S/~0.0029 por conversación. Los dueños completaron sin ayuda el 92.0\,\% de las tareas de configuración y calificaron el panel con 77.0 puntos SUS, y los expertos validaron el diseño con coeficientes V de Aiken de 0.87 o más. Se concluye que la plataforma automatiza de manera eficiente y accesible la atención de preventa en redes sociales, dentro de un entorno controlado.

\noindent\textbf{Palabras clave:} agentes conversacionales, generación aumentada por recuperación, visión por computador, plataforma sin código, microemprendimientos, comercio conversacional.

%---------------------------------------------------------------------- Abstract
\chapter*{ABSTRACT}
\addcontentsline{toc}{chapter}{ABSTRACT}

\begin{otherlanguage}{english}
Peruvian micro-enterprises that sell through social media answer their customers' inquiries by hand, and these inquiries often include photographs, while the available automation tools are costly, rigid or unable to interpret images. The aim of this research was to design and validate a platform that enables these businesses to create, without programming, personalized sales conversational agents that process text and images. The research was applied and propositional, followed the build-and-evaluate cycle of design science research and built a minimum viable product in Solo Scrum sprints. The platform integrates a conversational engine with retrieval-augmented generation over each business's catalog, a vision component that fuses visual and textual search, and a no-code configuration panel. Five micro-enterprises in Lima, which provided a corpus of 500 real pre-sales inquiries, and five experts took part. In the evaluation, with 401 inquiries run five times, the product resolved 91.6\,\% of the inquiries without human intervention and 91.6\,\% of those that included an image, 13.1 percentage points more than without the vision component; it answered in 1.80 seconds on average, handled 8.67 simultaneous conversations and cost PEN~0.0029 per conversation. The owners completed 92.0\,\% of the configuration tasks without help and rated the panel 77.0 on the System Usability Scale, and the experts validated the design with Aiken's V coefficients of 0.87 or higher. The platform automates pre-sales customer service for micro-enterprises on social media efficiently and affordably, within a controlled environment.

\noindent\textbf{Keywords:} conversational agents, retrieval-augmented generation, computer vision, no-code platform, micro-enterprises, conversational commerce.
\end{otherlanguage}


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

Esta investigación parte de una situación frecuente en el Perú: muchos microemprendedores venden sus productos por redes sociales y dedican buena parte de su tiempo a responder mensajes uno por uno. Este canal de venta sigue creciendo, pero las herramientas para gestionarlo son escasas, costosas o demasiado complicadas para quien no tiene formación técnica (Business Empresarial, 2025; Cámara Peruana de Comercio Electrónico [CAPECE], 2025).

El propósito de la investigación es diseñar y validar una plataforma que permita a estos negocios crear, sin programar, un agente conversacional de ventas que responda las consultas de preventa con la información de su propio catálogo e interprete las fotografías que envían los clientes. La plataforma se especifica en su arquitectura y se implementa en un producto mínimo viable (PMV) funcional, que integra un motor conversacional con generación aumentada por recuperación, un componente de visión por computador y un panel de configuración sin código.

La investigación es aplicada y de nivel propositivo, y sigue el ciclo de construcción y evaluación de la investigación en ciencias del diseño (Hevner et al., 2004). El desarrollo recorrió siete fases: el levantamiento de requisitos con entrevistas a cinco microemprendimientos de Lima y con sus historiales de conversación; el diseño de la arquitectura, del módulo de personalización y del componente multimodal; la construcción del PMV en sprints de Scrum Solo y su verificación; la evaluación del artefacto con un corpus de consultas reales, una prueba de carga, una prueba de usabilidad y el juicio de expertos; y el análisis de los resultados frente a criterios de validación tomados de la literatura.

Entre los resultados, las entrevistas mostraron que los cinco negocios reciben entre 25 y 40 conversaciones al día, que en cuatro de ellos atiende una sola persona, y que la mayoría de las consultas pregunta por la disponibilidad, la talla, el color o el precio de un producto. El PMV cubrió todos los requisitos funcionales con componentes reemplazables y permitió configurar el catálogo, los precios, las políticas y el tono sin escribir código. En la evaluación con 401 consultas reales, el agente resolvió sin intervención humana el 91.6\,%, con un tiempo medio de respuesta de 1.80 segundos y un costo de S/~0.0029 por conversación, y el componente de visión elevó del 78.6\,% al 91.6\,% las consultas con imagen resueltas. Los dueños calificaron el panel con 77.0 puntos en la escala SUS y cinco expertos validaron el diseño con coeficientes V de Aiken de 0.87 o más, de modo que los doce indicadores con criterio de validación lo cumplieron. El Capítulo~IV presenta estos resultados en detalle y los contrasta con los antecedentes.

El documento se organiza en cuatro capítulos. El Capítulo~I presenta el contexto, la justificación y la delimitación de la investigación; describe y formula el problema; plantea los objetivos; operacionaliza el artefacto en dimensiones e indicadores con sus criterios de validación, y revisa los antecedentes mediante una búsqueda sistemática. El Capítulo~II desarrolla el marco teórico (comercio conversacional, sistemas de recomendación conversacional, modelos de lenguaje, generación aumentada por recuperación y visión por computador), define los conceptos clave y expone el marco metodológico: tipo y diseño de la investigación, método, muestras, técnicas e instrumentos. El Capítulo~III documenta el desarrollo del artefacto fase por fase: el levantamiento de requisitos con los microemprendimientos, el diseño de la arquitectura, del módulo de personalización y del componente multimodal, la construcción del PMV y su verificación. El Capítulo~IV presenta los resultados de las pruebas del PMV, de la prueba de usabilidad y de la evaluación por expertos, y los discute frente a los criterios de validación y los antecedentes. Cierran el documento las conclusiones, las recomendaciones, las referencias y los anexos, que reúnen los instrumentos y la documentación del desarrollo.

```latex
%------------------------------------------------------------------------------
```
## Generalidades

### Contexto

El sector empresarial peruano está conformado, casi en su totalidad, por micro y pequeñas empresas. Según el Ministerio de la Producción (PRODUCE, 2025), al cierre de 2024 operaban en el país 2.33 millones de mipyme formales, lo que representó un aumento de 1.6% respecto del año anterior. Estas unidades constituyen el 99.3% de las empresas formales, generan el 89.1% del empleo privado y aportan el 22.7% del valor total de ventas del sector formal. Dentro de este conjunto, las microempresas son ampliamente mayoritarias, pues concentran cerca del 96% de las unidades y alrededor del 71% del empleo privado del país (PRODUCE, 2025).

El canal digital ha crecido con rapidez. La CAPECE (2025) reporta que en 2024 el comercio electrónico peruano movió aproximadamente US\$15\,600 millones, una cifra 21.2% mayor que la del año previo y equivalente al 5.5% del PBI; ese mismo año, 18.7 millones de peruanos compraron en línea. Para este estudio, el dato más relevante es cómo se vende: de los cerca de 335\,000 comercios que operan por internet, solo el 8% tiene una tienda virtual propia, y la mayoría vende directamente por redes sociales y aplicaciones de mensajería, en lo que el propio gremio denomina ``ecommerce conversacional'' (CAPECE, 2025).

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

Esta necesidad coincide con lo que se ha llamado democratización de la inteligencia artificial: ampliar su desarrollo y su uso más allá de los especialistas mediante plataformas sin código que reducen las barreras técnicas (Sundberg y Holmström, 2023). Esta investigación propone una plataforma pensada para el microemprendedor peruano, que muchas veces gestiona su negocio desde dispositivos móviles y sin formación en ingeniería de sistemas. El proyecto se alinea con iniciativas nacionales como el Programa Tu Empresa del Ministerio de la Producción, que promueve la digitalización accesible de las MYPE (PRODUCE, 2020), y con los lineamientos del Programa de las Naciones Unidas para el Desarrollo (PNUD) en el Perú, que tratan la reducción de la brecha digital como un eje de competitividad e inclusión económica (PNUD, 2024).

### Delimitación de la investigación

Este trabajo se circunscribe al diseño y la validación de una plataforma para la creación de agentes conversacionales de ventas con capacidades multimodales (texto e imagen), es decir, a su arquitectura y a la especificación de sus componentes, a la construcción de un producto mínimo viable funcional que la implementa y a la validación de ambos frente a los criterios definidos. La plataforma está orientada a los microemprendimientos peruanos que comercializan sus productos a través de redes sociales y aplicaciones de mensajería, principalmente Facebook, Instagram, WhatsApp y TikTok.

#### Delimitación temática

El estudio se centra en automatizar la atención al cliente durante la etapa de preventa, esto es, resolver consultas sobre disponibilidad, características y precios de los productos, así como recomendar artículos a partir de texto e imágenes. Quedan fuera del alcance la gestión de pagos en línea, la logística de despacho, los procesos de posventa y la integración con sistemas de facturación electrónica, aspectos que podrán abordarse en investigaciones posteriores. Tampoco se automatiza el cierre de la venta: cuando el cliente decide comprar, el agente deriva la conversación al dueño del negocio, que concreta el pedido por sus canales habituales. El trabajo abarca el diseño completo de la solución, su implementación en un producto mínimo viable y su evaluación, y produce dos entregables:

<!-- lista: itemize [leftmargin=1.2cm,itemsep=6pt] -->
- La plataforma, especificada a nivel de arquitectura: sus componentes, las interfaces entre ellos y el modelo de despliegue. Es el artefacto tecnológico del estudio, y sobre su arquitectura se evalúan los escenarios de calidad y el juicio de expertos.
- Un producto mínimo viable (PMV) funcional, entendido como la versión de un producto que permite obtener el mayor aprendizaje validado sobre sus usuarios con el menor esfuerzo (Ries, 2011). El PMV implementa la arquitectura en su alcance mínimo: un panel web sin código en el que el microemprendedor registra su catálogo a partir de fotografías y configura precios, políticas de envío y tono de comunicación, y el agente conversacional, que responde las consultas de preventa con generación aumentada por recuperación sobre ese catálogo, interpreta las imágenes que envía el cliente y le muestra las fotografías de los productos que le ofrece.
<!-- fin de lista -->

El PMV se ejecuta en un entorno controlado. El agente atiende por canales de prueba, una interfaz de chat web y un bot de Telegram, y se evalúa con las consultas reales del corpus. Quedan fuera del alcance el despliegue en producción, la integración con la API de WhatsApp Business y la prueba de campo con clientes reales.

#### Delimitación espacial

El estudio se realizó con un grupo reducido e intencional de microemprendimientos de Lima Metropolitana, elegidos entre las categorías con alto componente visual, como moda, calzado y accesorios, por ser las que más se benefician del procesamiento multimodal de imágenes. Participaron cinco negocios que venden ropa de mujer, ropa infantil y peluches por Facebook Marketplace y WhatsApp; sus entrevistas sustentaron los requisitos, sus historiales de conversación formaron el corpus de consultas y sus dueños participaron en la prueba de usabilidad. La evaluación se realizó mediante pruebas del PMV con ese corpus, pruebas de carga, escenarios de calidad, la prueba de usabilidad del panel de configuración y el juicio de cinco expertos. Los resultados se interpretan dentro de este contexto específico y no pretenden generalizarse al universo total de MYPE del país ni a otros rubros o canales.

#### Delimitación temporal

El estudio se desarrolló entre octubre y diciembre de 2026. En ese periodo se levantaron los requisitos y el corpus de consultas, se construyó el PMV y se realizó su evaluación.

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
\itshape ¿Cómo diseñar y validar una plataforma que permita a los microemprendimientos crear agentes conversacionales de ventas personalizados, capaces de procesar texto e imágenes, mediante la especificación de su arquitectura y su implementación en un producto mínimo viable funcional, para automatizar de manera eficiente y accesible la atención al cliente en redes sociales?
\end{quote}

```
#### Problemas específicos

De la pregunta general se desprenden cuatro problemas específicos que orientan el desarrollo de la investigación:

<!-- lista: enumerate [leftmargin=1.2cm,itemsep=6pt] -->
1. ¿Cómo diseñar la arquitectura de la plataforma e implementarla en un producto mínimo viable funcional, de modo que integre el motor conversacional basado en generación aumentada por recuperación con el componente de visión por computador, de forma eficiente y desplegable en entornos con recursos limitados?
2. ¿Cómo diseñar e implementar un módulo de personalización que adapte la plataforma al catálogo, los precios, las políticas de envío y el tono de cada negocio sin exigir conocimientos técnicos al microemprendedor?
3. ¿Cómo diseñar e implementar un componente multimodal que, mediante la fusión de representaciones visuales y textuales, mejore la resolución de las consultas con imágenes frente a un enfoque basado únicamente en texto?
4. ¿Cómo validar, mediante un producto mínimo viable funcional, que la plataforma propuesta satisface los requisitos funcionales y de calidad esperados y resulta factible para los microemprendimientos?
<!-- fin de lista -->

```latex
%------------------------------------------------------------------------------
```
## Objetivos del estudio

### Objetivo general

Diseñar y validar una plataforma que permita a los microemprendimientos crear agentes conversacionales de ventas personalizados, capaces de procesar texto e imágenes, mediante la especificación de su arquitectura y su implementación en un producto mínimo viable funcional, con el fin de automatizar la atención al cliente en redes sociales de manera eficiente y accesible.

### Objetivos específicos

<!-- lista: enumerate [leftmargin=1.2cm,itemsep=6pt] -->
1. Diseñar la arquitectura de la plataforma e implementarla en un producto mínimo viable funcional, integrando el motor conversacional, apoyado en un enfoque de generación aumentada por recuperación que combine la recuperación de información y la generación de lenguaje, con el componente de visión por computador destinado al análisis de imágenes de productos.
2. Diseñar e implementar un módulo de personalización adaptable a cada negocio, que permita configurar el catálogo, los precios, las políticas de envío y el tono de comunicación sin requerir conocimientos técnicos del usuario.
3. Diseñar e implementar el componente multimodal para el análisis de imágenes, definiendo una estrategia de fusión de representaciones visuales y textuales orientada a mejorar la relevancia de las recomendaciones frente a los enfoques unimodales.
4. Validar la plataforma propuesta mediante pruebas sobre el producto mínimo viable funcional, escenarios de calidad y juicio de expertos, verificando su adecuación a los requisitos funcionales y de calidad y su factibilidad para los microemprendimientos.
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

El cumplimiento de los objetivos se verificó con los siguientes criterios, cuyos valores se toman de la literatura o se calculan con procedimientos publicados.

Para D1, el tiempo medio de respuesta (D1.3) no debe superar los 10 segundos, límite a partir del cual el usuario deja de mantener la atención en el diálogo con el sistema (Nielsen, 1993); como referencia, un sistema de búsqueda de productos multimodal basado en RAG registró una latencia media de 1.9 segundos (Jadav, 2025). La capacidad de acceso simultáneo (D1.4) debe ser igual o mayor que el número de conversaciones simultáneas que recibe el negocio en su hora de mayor demanda, calculado con la ley de Little como el producto de la tasa de llegada de conversaciones por la duración media de una conversación (Little, 1961), datos que se obtienen de los historiales de M1 y M2. El costo por conversación (D1.5) debe ser menor que el costo de atenderla a mano, que se estima con la remuneración mínima vital, de S/~1\,230 mensuales desde octubre de 2026 (Ministerio de Trabajo y Promoción del Empleo, 2026), la jornada máxima de 48 horas semanales (Congreso Constituyente Democrático, 1993) y el tiempo de atención por conversación registrado en M1.

Para D2, el panel de configuración del PMV debe alcanzar un puntaje SUS igual o superior a 68, valor que se emplea como promedio de referencia de la escala (Sauro y Lewis, 2016).

Para D3, la proporción de consultas resueltas sin intervención humana (D3.1) y la de consultas con imagen resueltas dentro de la conversación (D3.2) deben ser iguales o superiores al 65%, tasa de éxito que alcanzó un sistema de búsqueda conversacional multimodal de moda en cinco turnos o menos (Vy et al., 2025). La ganancia frente a la versión solo textual (D3.3) debe ser positiva, como se observó al comparar la fusión de texto e imagen con los enfoques de una sola modalidad (Balachandran y Masum, 2025a).

Para D4, todos los criterios evaluados por el panel deben obtener un coeficiente V de Aiken igual o superior a 0.80 (Aiken, 1985; Escurra, 1988), y deben satisfacerse todos los escenarios de calidad calificados como de importancia alta en el árbol de utilidad. En ATAM, los escenarios se priorizan según su importancia para el sistema y su dificultad, y los que no se satisfacen se registran como riesgos (Kazman et al., 2000).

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
\begin{longtable}{>{\raggedright\arraybackslash}p{1.8cm}
                  >{\raggedright\arraybackslash}p{2.9cm}
                  >{\raggedright\arraybackslash}p{2.9cm}
                  >{\raggedright\arraybackslash}p{1.8cm}
                  >{\raggedright\arraybackslash}p{3.4cm}
                  >{\raggedright\arraybackslash}p{4.6cm}
                  >{\raggedright\arraybackslash}p{2.9cm}
                  >{\raggedright\arraybackslash}p{2.0cm}}
\caption{Operacionalización y evaluación del artefacto tecnológico}
\label{tab:operacionalizacion}\\
\hline
\rowcolor{encabezado}
\textbf{Artefacto tecnológico} & \textbf{Definición conceptual} & \textbf{Definición operacional} & \textbf{Dimensión} & \textbf{Indicadores (unidad)} & \textbf{Fórmula} & \textbf{Fuente de datos} & \textbf{Fuente bibliográfica}\\
\hline
\endfirsthead
\caption[]{Operacionalización y evaluación del artefacto tecnológico (continuación)}\\
\hline
\rowcolor{encabezado}
\textbf{Artefacto tecnológico} & \textbf{Definición conceptual} & \textbf{Definición operacional} & \textbf{Dimensión} & \textbf{Indicadores (unidad)} & \textbf{Fórmula} & \textbf{Fuente de datos} & \textbf{Fuente bibliográfica}\\
\hline
\endhead
\hline
\endfoot
Plataforma para la creación de agentes conversacionales de ventas personalizados con capacidades multimodales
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
D1.1: matriz de trazabilidad entre requisitos y componentes.\newline
D1.2: vista de componentes e interfaces y pruebas de sustitución en el PMV.\newline
D1.3: registro de tiempos del PMV en la evaluación con el corpus M2.\newline
D1.4: prueba de carga del PMV; demanda pico de las entrevistas a M1.\newline
D1.5: registro de tokens y costos del PMV; costo mensual del servidor.
&
D1.1: ISO/IEC 25023, FCp-1-G (ISO, 2016b).\newline
D1.2: ISO/IEC 25023, MMo-1-G (ISO, 2016b).\newline
D1.3: ISO/IEC 25023, PTb-1-G (ISO, 2016b).\newline
D1.4: ISO/IEC 25023, PCa-2-G (ISO, 2016b).\newline
D1.5: Vu et al. (2026).
\\ \cline{4-8}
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
D2.1: lista de parámetros configurables del panel del PMV.\newline
D2.2 a D2.4: ficha de observación de la prueba de usabilidad con M1.\newline
D2.5: cuestionario SUS aplicado a M1.
&
D2.1: ISO/IEC 25023, FCp-1-G (ISO, 2016b).\newline
D2.2: ISO/IEC 25022, Ef-1-G (ISO, 2016a).\newline
D2.3: ISO/IEC 25022, Ef-3-G (ISO, 2016a).\newline
D2.4: ISO/IEC 25022, Ey-1-G (ISO, 2016a).\newline
D2.5: Brooke (1996).
\\ \cline{4-8}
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
D3.1 y D3.2: fichas de evaluación de respuestas del corpus M2 (Anexo~C).\newline
D3.3: las mismas fichas, con la visión activada y desactivada.
&
D3.1 y D3.2: ISO/IEC 25022, Ef-1-G, aplicada a las consultas como tareas del agente (ISO, 2016a).\newline
D3.3: diferencia entre dos valores de D3.2.
\\ \cline{4-8}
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
D4.1: fichas de validación del panel M3 (Anexo~D).\newline
D4.2 y D4.3: plantilla de escenarios y árbol de utilidad (Anexo~E).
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
¿Cómo diseñar y validar una plataforma que permita a los microemprendimientos crear agentes conversacionales de ventas personalizados, capaces de procesar texto e imágenes, mediante la especificación de su arquitectura y su implementación en un producto mínimo viable funcional, para automatizar de manera eficiente y accesible la atención al cliente en redes sociales?
&
\textbf{Objetivo general}\newline
Diseñar y validar una plataforma que permita a los microemprendimientos crear agentes conversacionales de ventas personalizados, capaces de procesar texto e imágenes, mediante la especificación de su arquitectura y su implementación en un producto mínimo viable funcional, con el fin de automatizar la atención al cliente en redes sociales de manera eficiente y accesible.
&
\textbf{Artefacto:} Plataforma para la creación de agentes conversacionales de ventas personalizados con capacidades multimodales.
&
Componentes D1 a D3 y evaluación D4 (detalle en las filas siguientes y en la Tabla~\ref{tab:operacionalizacion}).
\\ \hline
%--------------------------------------------------------------- E1
\textbf{PE1}\newline
¿Cómo diseñar la arquitectura de la plataforma e implementarla en un producto mínimo viable funcional, de modo que integre el motor conversacional basado en generación aumentada por recuperación con el componente de visión por computador, de forma eficiente y desplegable en entornos con recursos limitados?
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
¿Cómo validar, mediante un producto mínimo viable funcional, que la plataforma propuesta satisface los requisitos funcionales y de calidad esperados y resulta factible para los microemprendimientos?
&
\textbf{OE4}\newline
Validar la plataforma propuesta mediante pruebas sobre el producto mínimo viable funcional, escenarios de calidad y juicio de expertos, verificando su adecuación a los requisitos funcionales y de calidad y su factibilidad para los microemprendimientos.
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

Las Tablas~\ref{tab:operacionalizacion} y~\ref{tab:matriz} resumen los indicadores, y la Tabla~\ref{tab:operacionalizacion} presenta su fórmula. A continuación se describe cada uno: qué mide, de dónde se obtiene el dato y cómo se interpreta.

#### D1. Arquitectura y motor conversacional basado en RAG

```latex
\textbf{D1.1 Completitud funcional de la arquitectura.} Mide qué proporción de los requisitos funcionales obtenidos en el levantamiento de requisitos queda asignada a al menos un componente de la arquitectura. Se calcula con la medida FCp-1-G de la ISO/IEC 25023 (ISO, 2016b) sobre una matriz de trazabilidad entre requisitos y componentes. Un valor de 100\% indica que ningún requisito queda sin atender en el diseño.

\textbf{D1.2 Acoplamiento de componentes.} Evalúa la modularidad de la arquitectura: qué proporción de los componentes que deben ser independientes puede modificarse sin afectar a otros. Se aplica la medida MMo-1-G (ISO, 2016b) sobre la vista de componentes y sus interfaces. Interesa sobre todo en el motor conversacional y en el componente de visión, cuyos modelos pueden cambiar de versión o de proveedor, una dificultad que Yang et al. (2025) identificaron al mantener su asistente basado en RAG.

\textbf{D1.3 Tiempo medio de respuesta.} Mide cuánto tarda el PMV en responder una consulta del escenario típico, desde que recibe el mensaje hasta que envía la respuesta. Sigue la medida PTb-1-G (ISO, 2016b): cada tarea del escenario se ejecuta en el PMV, se registra su tiempo total, que incluye el análisis de la imagen, la recuperación y la generación, y se promedia sobre las n tareas. El criterio es no superar los 10 segundos (Nielsen, 1993).

\textbf{D1.4 Capacidad de acceso simultáneo.} Mide cuántas conversaciones puede atender el PMV al mismo tiempo con el modelo de despliegue propuesto. Sigue la medida PCa-2-G (ISO, 2016b): en cada escenario de la prueba de carga se registra el máximo de conversaciones simultáneas que el PMV atiende, y el indicador es el promedio entre escenarios. El resultado se compara con la demanda pico del negocio, que según la ley de Little equivale a la tasa de llegada de conversaciones multiplicada por su duración media (Little, 1961).

\textbf{D1.5 Costo por conversación.} Expresa el costo operativo de atender una conversación, métrica que Vu et al. (2026) emplean para comparar configuraciones de agentes conversacionales. Considera el costo de infraestructura y de uso de modelos registrado durante las pruebas del PMV. El resultado se contrasta con los volúmenes mensuales de un microemprendimiento típico, registrados en el levantamiento de requisitos, y con el costo de atender la misma conversación a mano, calculado a partir de la remuneración mínima vital, para juzgar si la solución es asequible para este segmento.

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

Se formularon seis consultas, una por cada línea de investigación relacionada con el problema o con la solución. Cada consulta combina, mediante operadores booleanos, bloques de conceptos con sus sinónimos en inglés; se emplearon comillas para las frases exactas y el truncamiento (\*) para cubrir variantes de una misma palabra. La Tabla~\ref{tab:consultas} presenta las cadenas en la sintaxis de Scopus; en las demás bases se conservaron los mismos bloques de conceptos y se ajustó la sintaxis a los operadores y límites de cada una. El Anexo~G registra la cadena exacta y el número de resultados de cada consulta en cada base.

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

Las consultas de las líneas L4 y L5 se reformularon antes de revisar los resultados, porque sus versiones iniciales eran demasiado amplias: Q4 aceptaba cualquier uso de la inteligencia artificial en pequeñas empresas y Q5 recuperaba cualquier chatbot aplicado. Las versiones definitivas, Q4b y Q5b, exigen un término referido a chatbots o a inteligencia artificial generativa y uno de desarrollo sin código o de bajo código, respectivamente; los registros de las consultas iniciales no pasaron a la depuración.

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

La selección se realizó en cinco etapas sucesivas: identificación, depuración, revisión de título y resumen, revisión del texto completo e inclusión. La razón de cada exclusión se registró con el código del criterio correspondiente, de modo que cada decisión puede verificarse. La Figura~\ref{fig:prisma} presenta el número de registros en cada etapa con el formato del diagrama de flujo de PRISMA 2020 (Page et al., 2021).

```latex
\begin{figure}[!htbp]
\centering
\caption{Diagrama de flujo de la selección de los estudios}
\label{fig:prisma}
\begin{tikzpicture}[
  font=\sffamily\footnotesize,
  every node/.append style={execute at begin node={\hyphenpenalty=10000\exhyphenpenalty=10000}},
  caja/.style={draw=guinda, fill=guinda!4, line width=0.7pt, rounded corners=1.5pt, align=center,
               text width=54mm, minimum height=11mm, inner sep=3pt, text=black!90},
  excl/.style={draw=guinda, fill=white, line width=0.6pt, rounded corners=1.5pt, align=left,
               text width=60mm, minimum height=11mm, inner sep=3pt, text=black!85},
  etapa/.style={draw=guinda, fill=guinda!14, line width=0.7pt, rounded corners=1.5pt,
                font=\sffamily\footnotesize\bfseries, text=black!90},
  flecha/.style={-{Stealth[length=2mm]}, line width=0.8pt, guinda}
]
% Columna principal (x = 4.1) y columna de exclusiones (x = 10.5)
\node[caja] (id)   at (4.1,  0.0) {Registros identificados\\[1pt]
  Bases de datos (n~=~1\,828)\\ Búsqueda exploratoria (n~=~10)};
\node[caja] (crib) at (4.1, -2.4) {Registros cribados por título y resumen\\ (n~=~1\,471)};
\node[caja] (eleg) at (4.1, -4.8) {Estudios elegibles\\ (n~=~198)};
\node[caja] (busc) at (4.1, -6.9) {Textos completos buscados\\ (n~=~25)};
\node[caja] (eval) at (4.1, -8.7) {Textos completos evaluados\\ (n~=~24)};
\node[caja, fill=guinda!14] (incl) at (4.1,-10.7) {\textbf{Estudios incluidos en los antecedentes (n~=~24)}\\[1pt]
  L1: 6; L2: 7; L3: 4; L4: 2; L5: 4; L6: 1};

\node[excl] (dup)  at (10.75,  0.0) {Registros eliminados antes del cribado:\\ duplicados (n~=~367)};
\node[excl] (exc1) at (10.75, -2.4) {Registros excluidos (n~=~1\,273):\\
  EC1, tema lateral (n~=~1\,051)\\ EC5, dominio sin transferencia (n~=~200)\\ EC3, información insuficiente (n~=~22)};
\node[excl] (exc2) at (10.75, -4.8) {No seleccionados para la lectura completa (n~=~173): no abordan dos componentes de la propuesta en un contexto comercial};
\node[excl] (exc3) at (10.75, -6.9) {Textos completos no recuperados:\\ EC6 (n~=~1)};
\node[excl] (exc4) at (10.75, -8.7) {Excluidos tras la evaluación\\ (n~=~0)};

\foreach \a/\b in {id/crib, crib/eleg, eleg/busc, busc/eval, eval/incl}
  \draw[flecha] (\a.south) -- (\b.north);
\foreach \a/\b in {id/dup, crib/exc1, eleg/exc2, busc/exc3, eval/exc4}
  \draw[flecha] (\a.east) -- (\b.west);

% Etapas
\node[etapa, rotate=90, minimum width=26mm, minimum height=6mm] at (0.3, 0.0) {Identificación};
\node[etapa, rotate=90, minimum width=81mm, minimum height=6mm] at (0.3,-5.55) {Cribado};
\node[etapa, rotate=90, minimum width=18mm, minimum height=6mm] at (0.3,-10.7) {Inclusión};
\end{tikzpicture}
\notafig{Adaptado del diagrama de flujo de PRISMA 2020 para revisiones nuevas con búsquedas en bases de datos y en otras fuentes. EC = criterio de exclusión (Tabla~\ref{tab:criterios_seleccion}); L1 a L6 = líneas de investigación.}{Elaboración propia, a partir de Page et al. (2021).}
\end{figure}

```
#### Identificación y depuración

Las cuatro bases de datos aportaron 1\,828 registros exportados, a los que se sumaron 10 estudios identificados en una búsqueda exploratoria previa. Los registros se unificaron y se eliminaron los duplicados, identificados por coincidencia del DOI o, cuando este faltaba, del título normalizado; cuando un mismo estudio aparecía en varias bases, se conservó un solo registro. De este modo se eliminaron 367 duplicados, entre ellos dos estudios de la búsqueda exploratoria que también aparecieron en las búsquedas (Balachandran y Masum, 2025a; Fan et al., 2023), y quedaron 1\,471 registros únicos.

#### Revisión de título y resumen

Los 1\,471 registros se revisaron por título y, cuando este no permitía decidir, por su resumen. Se excluyeron 1\,273 registros. El motivo más frecuente fue EC1 (1\,051 registros): muchos estudios contienen los términos de búsqueda pero tratan otros problemas, como la recomendación de contenidos audiovisuales, la seguridad de los modelos de lenguaje o la adopción de inteligencia artificial en procesos internos. El segundo motivo fue EC5 (200 registros), que agrupa chatbots y asistentes aplicados a salud, educación, banca o gestión interna, cuyos requisitos difieren de los de la atención comercial. Por último, 22 registros se excluyeron por EC3, principalmente actas de congresos y presentaciones de talleres sin método identificable. Superaron esta etapa 198 estudios, distribuidos en las seis líneas de investigación.

#### Revisión del texto completo

Se seleccionaron para la lectura completa los estudios que cumplían dos condiciones: abordar al menos dos componentes de la propuesta (por ejemplo, conversación y comercio, multimodalidad y recuperación, o chatbots y micro o pequeñas empresas) y situarse en un contexto comercial o de pequeños negocios. Además, se procuró que cada una de las seis líneas de investigación quedara representada por al menos un estudio. Los demás estudios elegibles se conservan en el registro de depuración. Esta selección es una limitación de la revisión: aunque el proceso se informa con el diagrama de flujo de PRISMA 2020 (Page et al., 2021), la revisión no aplicó todos los elementos de una revisión sistemática, como la evaluación de la calidad de los estudios, y los antecedentes reúnen la literatura más cercana a la propuesta, pero no todos los estudios elegibles.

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

Frente a estos estudios, la propuesta se sitúa en la preventa de microemprendimientos peruanos que venden por redes sociales. Combina un modelo de lenguaje con RAG sobre el catálogo del negocio, un componente de visión por computador para las imágenes que envían los compradores y un módulo de configuración sin código, sin ajuste fino de los modelos. A diferencia de los trabajos revisados, se evaluó con consultas reales de microemprendimientos de Lima, con microemprendedores como usuarios del módulo de configuración y con un panel de expertos, y midió en un producto mínimo viable funcional el tiempo de respuesta, el costo por conversación, la proporción de consultas resueltas, la usabilidad y la validez del diseño.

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

Las plataformas revisadas superan el valor de referencia de 68 puntos en la escala SUS (Sauro y Lewis, 2016) en todos los casos en que se midió, con puntajes de 79 a 92 (Conrardy et al., 2026; Quiles et al., 2026; Vu et al., 2026), pero la línea presenta tres límites. Primero, la usabilidad se evaluó con muestras pequeñas y, en su mayoría, con participantes de formación técnica; cuando se distinguió entre perfiles, quienes no tenían formación técnica otorgaron puntuaciones menores (Conrardy et al., 2026). Segundo, cuanto más se delega en el modelo de lenguaje la construcción del agente, menos confiable es el resultado en las solicitudes complejas (Quiles et al., 2026), lo que favorece configuraciones acotadas, como las de Vu et al. (2026). Tercero, todas las plataformas son textuales y de propósito general: ninguna incorpora el catálogo de un negocio ni el análisis de imágenes, que son centrales en la venta por redes sociales. La única que se dirige expresamente a pequeños negocios, la de Xie et al. (2026), comparte esta última limitación.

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

En síntesis, la literatura muestra que combinar información visual y textual mejora la búsqueda y la recomendación de productos, que los asistentes basados en RAG pueden ofrecerse a pequeños negocios con recursos limitados y que las plataformas sin código permiten crear agentes con una usabilidad aceptable. Estos resultados, sin embargo, se obtienen por separado, con imágenes de catálogo y en contextos distintos al de los microemprendimientos que venden por redes sociales, donde la única experiencia documentada emplea respuestas fijas (Malvin et al., 2022). Esta investigación diseña una plataforma que integra la recuperación sobre el catálogo del negocio, el análisis de las imágenes que envían los compradores y una configuración sin código, la implementa en un PMV funcional y la evalúa con consultas reales de microemprendimientos peruanos.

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

En el Perú, una microempresa se define principalmente por su nivel de ventas anuales, que no debe superar las 150 unidades impositivas tributarias (Congreso de la República del Perú, 2013). Junto con las pequeñas y medianas empresas, las microempresas representan la gran mayoría de las unidades formales y concentran buena parte del empleo privado (PRODUCE, 2025). Tienen recursos humanos y financieros limitados, dependen mucho del propietario en la operación diaria y sus procesos están poco digitalizados (Business Empresarial, 2025; Malvin et al., 2022), rasgos que condicionan el tipo de tecnología que pueden adoptar (Lupiyoadi et al., 2025).

El comercio electrónico (e-commerce) es la compraventa de bienes y servicios a través de medios digitales (Laudon y Traver, 2021). En su forma clásica se apoya en una tienda virtual con catálogo y carrito de compra, en la que el cliente navega, selecciona y paga por su cuenta. El comercio conversacional (conversational commerce o c-commerce), en cambio, construye la venta dentro de una conversación en aplicaciones de mensajería, con frecuencia mediada por chatbots (Sidlauskiene et al., 2023). Cuando la actividad comercial se apoya en las redes sociales se habla además de comercio social (social commerce) (Liang y Turban, 2011). En el comercio conversacional, el cliente pregunta, negocia, solicita imágenes adicionales y confirma su pedido mediante mensajes en lenguaje natural, y lo que desea se va precisando a lo largo del diálogo. En el Perú, la mayor parte del comercio digital de los pequeños emprendedores ocurre bajo esta modalidad y no en tiendas virtuales propias (CAPECE, 2025). Esta forma de operar define los requisitos de cualquier solución que pretenda asistir a los microemprendimientos.

#### Adopción tecnológica: el modelo UTAUT

La adopción de una tecnología depende de su capacidad técnica y también de cómo la perciben sus usuarios potenciales. El marco más consolidado para explicarla es la teoría unificada de aceptación y uso de la tecnología (UTAUT), formulada por Venkatesh et al. (2003) a partir de la integración de ocho modelos previos. La UTAUT identifica cuatro constructos que determinan la intención de uso y el uso efectivo de una tecnología: la expectativa de desempeño, entendida como el grado en que el usuario cree que la herramienta mejorará su rendimiento; la expectativa de esfuerzo, es decir, la facilidad de uso percibida; la influencia social, que se refiere a la presión del entorno para utilizarla; y las condiciones facilitadoras, esto es, la disponibilidad de recursos y de soporte para emplearla. El modelo incorpora además variables moderadoras como la edad, el género y la experiencia (véase la Figura~\ref{fig:utaut}).

```latex
\begin{figure}[htbp]
\centering
\caption{Modelo de la teoría unificada de aceptación y uso de la tecnología (UTAUT)}
\label{fig:utaut}
\begin{tikzpicture}[
  font=\sffamily\footnotesize,
  every node/.append style={execute at begin node={\hyphenpenalty=10000\exhyphenpenalty=10000}},
  constructo/.style={draw=guinda, fill=guinda!4, line width=0.7pt, rounded corners=1.5pt, align=center,
                     text width=27mm, minimum height=10mm, inner sep=2pt, text=black!90, font=\sffamily\footnotesize\bfseries},
  resultado/.style={constructo, fill=guinda!14},
  moderador/.style={draw=guinda, fill=white, line width=0.6pt, rounded corners=1.5pt, align=center,
                    text width=22mm, minimum height=9mm, inner sep=2pt, text=black!85},
  efecto/.style={-{Stealth[length=2mm]}, line width=0.9pt, guinda},
  modera/.style={-{Stealth[length=1.6mm]}, line width=0.5pt, guinda!70},
  punto/.style={circle, fill=guinda, inner sep=0pt, minimum size=1.6mm}
]
% Constructos determinantes
\node[constructo] (pe) at (1.5,5.0) {Expectativa de desempeño};
\node[constructo] (ee) at (1.5,3.8) {Expectativa de esfuerzo};
\node[constructo] (si) at (1.5,2.6) {Influencia social};
\node[constructo] (fc) at (1.5,1.4) {Condiciones facilitadoras};
\node[resultado, text width=22mm] (bi) at (9.6,3.8) {Intención de uso};
\node[resultado, text width=29mm] (ub) at (12.95,3.8) {Comportamiento de uso};

% Efectos directos
\draw[efecto] (pe.east) -- (8.0,5.0) |- ([yshift=3mm]bi.west);
\draw[efecto] (ee.east) -- (bi.west);
\draw[efecto] (si.east) -- (8.0,2.6) |- ([yshift=-3mm]bi.west);
\draw[efecto] (bi) -- (ub);
\draw[efecto] (fc.east) -- (12.95,1.4) -- (ub.south);

% Moderadores
\node[moderador] (g) at (2.3,-0.45) {Género};
\node[moderador] (a) at (4.75,-0.45) {Edad};
\node[moderador] (x) at (7.2,-0.45) {Experiencia};
\node[moderador] (v) at (9.65,-0.45) {Voluntariedad de uso};
% Cada flecha termina en el efecto que modera (Venkatesh et al., 2003)
\foreach \o/\px/\py in {-0.3/3.15/5.0, 0/3.45/3.8, 0.3/3.75/2.6}
  {\node[punto] at (\px,\py) {}; \draw[modera] ([xshift=\o cm]g.north) -- (\px,\py);}
\foreach \o/\px/\py in {-0.45/4.45/5.0, -0.15/4.75/3.8, 0.15/5.05/2.6, 0.45/5.35/1.4}
  {\node[punto] at (\px,\py) {}; \draw[modera] ([xshift=\o cm]a.north) -- (\px,\py);}
\foreach \o/\px/\py in {-0.3/6.35/3.8, 0/6.65/2.6, 0.3/6.95/1.4}
  {\node[punto] at (\px,\py) {}; \draw[modera] ([xshift=\o cm]x.north) -- (\px,\py);}
\node[punto] at (7.6,2.6) {}; \draw[modera] (v.north) -- (7.6,2.6);
\end{tikzpicture}
\notafig{El modelo integra cuatro constructos determinantes de la intención de uso y del uso efectivo de la tecnología, moderados por el género, la edad, la experiencia y la voluntariedad de uso. Cada punto marca el efecto que modera la variable de la que parte la flecha; las condiciones facilitadoras influyen directamente en el comportamiento de uso.}{Elaboración propia, adaptada de Venkatesh et al. (2003).}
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
\begin{tikzpicture}[
  font=\sffamily\footnotesize,
  every node/.append style={execute at begin node={\hyphenpenalty=10000\exhyphenpenalty=10000}},
  paso/.style={draw=guinda, line width=0.6pt, rounded corners=2pt, align=center, text width=27mm,
               minimum height=15mm, inner sep=3pt, text=black!85},
  usuario/.style={paso, fill=white},
  sistema/.style={paso, fill=guinda!8},
  flecha/.style={-{Stealth[length=1.9mm]}, line width=0.7pt, guinda},
  rotulo/.style={font=\sffamily\footnotesize\itshape, text=black!65, inner sep=2pt}
]
\node[usuario] (p1) at (1.45,0) {\textbf{1. El usuario} expresa una necesidad inicial};
\node[sistema] (p2) at (5.05,0) {\textbf{2. El sistema} actualiza su estimación de la preferencia};
\node[sistema] (p3) at (9.9,0) {\textbf{3. El sistema} pregunta por un atributo o recomienda un ítem};
\node[usuario] (p4) at (7.5,-2.75) {\textbf{4. El usuario} da su realimentación};
\node[draw=guinda, line width=0.6pt, rounded corners=4mm, fill=white, align=center, text width=27mm, inner sep=3pt,
      minimum height=15mm, text=black!85] (fin) at (12.6,-2.75) {\textbf{Fin:} el usuario acepta una recomendación};

\draw[flecha] (p1) -- (p2);
\draw[flecha] (p2.north) -- ++(0,0.7) -| node[rotulo, pos=0.25, above] {siguiente acción} (p3.north);
\draw[flecha] (p3.south) |- (p4.east);
\draw[flecha] (p4.west) -| node[rotulo, pos=0.75, left] {nuevo turno} (p2.south);
\draw[flecha] (p4.south) -- ++(0,-0.5) -| node[rotulo, pos=0.25, below] {aceptación} (fin.south);

% Leyenda
\node[usuario, text width=4mm, minimum height=4mm, inner sep=0pt] (lu) at (0.25,-2.4) {};
\node[anchor=west] at (lu.east) {acción del usuario};
\node[sistema, text width=4mm, minimum height=4mm, inner sep=0pt] (ls) at (0.25,-3.0) {};
\node[anchor=west] at (ls.east) {acción del sistema};
\end{tikzpicture}
\notafig{El sistema alterna entre preguntar por atributos y recomendar ítems, y actualiza su estimación de la preferencia del usuario en cada turno; el ciclo se repite hasta que el usuario acepta una recomendación.}{Elaboración propia, adaptada de Gao et al. (2021).}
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
\begin{tikzpicture}[
  font=\sffamily\footnotesize,
  every node/.append style={execute at begin node={\hyphenpenalty=10000\exhyphenpenalty=10000}},
  caja/.style={draw=guinda, fill=guinda!4, line width=0.6pt, rounded corners=1.5pt, align=center,
               text width=36mm, minimum height=7mm, inner sep=2pt, text=black!85},
  norma/.style={caja, fill=guinda!12},
  externa/.style={caja, fill=white},
  flecha/.style={-{Stealth[length=1.7mm]}, line width=0.6pt, guinda},
  salto/.style={-{Stealth[length=1.7mm]}, line width=0.6pt, guinda, rounded corners=3pt},
  suma/.style={circle, draw=guinda, fill=white, line width=0.6pt, inner sep=0pt, minimum size=4.2mm,
               path picture={\draw[guinda, line width=0.6pt]
                 (path picture bounding box.north) -- (path picture bounding box.south)
                 (path picture bounding box.west) -- (path picture bounding box.east);}},
  region/.style={draw=guinda, line width=0.6pt, rounded corners=4pt, fill=guinda!2},
  titulo/.style={font=\sffamily\small\bfseries},
  rotulo/.style={font=\sffamily\scriptsize, text=black!65, inner sep=1.5pt, align=center}
]
\def\xE{4.4} \def\xD{9.55}
% Regiones de las N capas idénticas (fondo)
\draw[region] (\xE-2.3,2.4) rectangle (\xE+2.1,6.75);
\draw[region] (\xD-2.1,2.4) rectangle (\xD+2.3,8.85);
\node[titulo] at (\xE-2.95,4.6) {$N\times$};
\node[titulo] at (\xD+2.95,5.6) {$N\times$};
\node[titulo] at (\xE,-0.9) {Codificador};
\node[titulo] at (\xD,-0.9) {Decodificador};

% ------------------------------------------------------------ Codificador
\node[externa] (ein) at (\xE,0) {Entrada};
\node[caja] (eemb) at (\xE,1.0) {Embedding de entrada};
\node[suma] (esum) at (\xE,1.85) {};
\node[externa, text width=19mm] (epos) at (\xE-3.4,1.85) {Codificación posicional};
\node[caja] (eatt) at (\xE,3.2) {Atención multicabeza};
\node[norma] (en1) at (\xE,4.15) {Suma y normalización};
\node[caja] (eff) at (\xE,5.25) {Red feed-forward};
\node[norma] (en2) at (\xE,6.2) {Suma y normalización};
\draw[flecha] (ein) -- (eemb); \draw[flecha] (eemb) -- (esum); \draw[flecha] (epos) -- (esum);
\draw[flecha] (esum) -- (eatt); \draw[flecha] (eatt) -- (en1); \draw[flecha] (en1) -- (eff);
\draw[flecha] (eff) -- (en2);
\draw[salto] (\xE,2.65) -- (\xE-2.15,2.65) |- (en1.west);
\draw[salto] (\xE,4.7) -- (\xE-2.15,4.7) |- (en2.west);

% ------------------------------------------------------------ Decodificador
\node[externa] (din) at (\xD,0) {Salidas (desplazadas a la derecha)};
\node[caja] (demb) at (\xD,1.0) {Embedding de salida};
\node[suma] (dsum) at (\xD,1.85) {};
\node[externa, text width=19mm] (dpos) at (\xD+3.4,1.85) {Codificación posicional};
\node[caja] (datt1) at (\xD,3.2) {Atención multicabeza enmascarada};
\node[norma] (dn1) at (\xD,4.15) {Suma y normalización};
\node[caja] (datt2) at (\xD,5.25) {Atención multicabeza};
\node[norma] (dn2) at (\xD,6.2) {Suma y normalización};
\node[caja] (dff) at (\xD,7.3) {Red feed-forward};
\node[norma] (dn3) at (\xD,8.25) {Suma y normalización};
\node[caja] (lin) at (\xD,9.65) {Capa lineal};
\node[caja] (smx) at (\xD,10.5) {Softmax};
\node[externa] (prob) at (\xD,11.35) {Probabilidades de salida};
\draw[flecha] (din) -- (demb); \draw[flecha] (demb) -- (dsum); \draw[flecha] (dpos) -- (dsum);
\draw[flecha] (dsum) -- (datt1); \draw[flecha] (datt1) -- (dn1); \draw[flecha] (dn1) -- (datt2);
\draw[flecha] (datt2) -- (dn2); \draw[flecha] (dn2) -- (dff); \draw[flecha] (dff) -- (dn3);
\draw[flecha] (dn3) -- (lin); \draw[flecha] (lin) -- (smx); \draw[flecha] (smx) -- (prob);
\draw[salto] (\xD,2.65) -- (\xD+2.15,2.65) |- (dn1.east);
\draw[salto] (\xD,4.7) -- (\xD+2.15,4.7) |- (dn2.east);
\draw[salto] (\xD,6.75) -- (\xD+2.15,6.75) |- (dn3.east);

% Salida del codificador: claves y valores de la atención del decodificador
\draw[flecha] (en2.north) -- (\xE,7.35) -| (6.98,5.25) -- (datt2.west);
\node[rotulo, anchor=south] at (5.7,7.35) {claves y valores};
\end{tikzpicture}
\notafig{La arquitectura combina bloques de atención multicabeza y redes feed-forward, tanto en el codificador como en el decodificador. Las flechas laterales son conexiones residuales, cuyo resultado se suma y normaliza; $N$ es el número de capas idénticas. El decodificador recibe del codificador las claves y los valores de su segunda capa de atención.}{Elaboración propia, adaptada de Vaswani et al. (2017).}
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
\begin{tikzpicture}[
  font=\sffamily\footnotesize,
  every node/.append style={execute at begin node={\hyphenpenalty=10000\exhyphenpenalty=10000}},
  caja/.style={draw=guinda, fill=guinda!4, line width=0.6pt, rounded corners=1.5pt, align=center,
               text width=24mm, minimum height=12mm, inner sep=2pt, text=black!85},
  datos/.style={caja, fill=white},
  etapa/.style={draw=guinda, line width=0.6pt, rounded corners=3pt},
  titulo/.style={font=\sffamily\small\bfseries, anchor=north west, inner sep=0pt},
  subtitulo/.style={font=\sffamily\scriptsize\itshape, text=black!60, inner sep=0pt},
  flecha/.style={-{Stealth[length=1.8mm]}, line width=0.6pt, guinda},
  rotulo/.style={font=\sffamily\scriptsize\itshape, text=black!65, align=center, inner sep=1.5pt}
]
% 1. Indexación: se ejecuta cuando cambia la base de conocimiento
\draw[etapa] (0,0) rectangle (14.2,-2.9);
\node[titulo] at (0.15,-0.15) {1. Indexación};
\node[subtitulo, anchor=north east] at (14.05,-0.2) {cada vez que cambia la base de conocimiento};
\node[datos, text width=30mm] (k) at (1.95,-1.75) {Base de conocimiento: catálogo, precios y políticas};
\node[caja] (f) at (5.6,-1.75) {Fragmentación en chunks};
\node[caja] (e) at (8.95,-1.75) {Modelo de embeddings};
\node[datos] (db) at (12.3,-1.75) {Base de datos vectorial};
\draw[flecha] (k) -- (f); \draw[flecha] (f) -- (e); \draw[flecha] (e) -- (db);

% 2 a 4: se ejecutan por cada consulta
\node[subtitulo, anchor=north west] at (0.15,-3.1) {por cada consulta del cliente};
\draw[etapa] (0,-3.5) rectangle (6.0,-8.4);
\node[titulo] at (0.15,-3.65) {2. Recuperación};
\draw[etapa] (6.25,-3.5) rectangle (9.9,-8.4);
\node[titulo] at (6.4,-3.65) {3. Aumentación};
\draw[etapa] (10.15,-3.5) rectangle (14.2,-8.4);
\node[titulo] at (10.3,-3.65) {4. Generación};

\node[datos] (q) at (1.6,-4.85) {Consulta del cliente};
\node[caja] (vq) at (1.6,-7.05) {Vectorización de la consulta};
\node[caja] (top) at (4.45,-7.05) {Fragmentos relevantes (top-$k$)};
\node[caja, minimum height=18mm] (p) at (8.075,-6.5) {Prompt = consulta + fragmentos recuperados};
\node[caja] (llm) at (12.175,-4.85) {Modelo de lenguaje (LLM)};
\node[datos] (r) at (12.175,-7.05) {Respuesta fundamentada};

\draw[flecha] (q) -- (vq);
\draw[flecha] (vq) -- (top);
\draw[flecha] (db.south) |- (4.45,-3.3) -- (top.north);
\node[rotulo, above] at (8.2,-3.3) {búsqueda por similitud del coseno};
\draw[flecha] (q.east) -| ([xshift=-5mm]p.north);
\draw[flecha] (top.east) -- (top.east -| p.west);
\draw[flecha] (p.east) -- ++(0.4,0) |- (llm.west);
\draw[flecha] (llm) -- (r);
\end{tikzpicture}
\notafig{El flujo comprende la indexación de la base de conocimiento, la recuperación de fragmentos relevantes, su incorporación al prompt y la generación de la respuesta. La indexación se repite cuando cambia la base de conocimiento; las etapas 2 a 4 se ejecutan con cada consulta, que se vectoriza con el mismo modelo de embeddings usado en la indexación.}{Elaboración propia, adaptada de Gao et al. (2023).}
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
\begin{tikzpicture}[
  font=\sffamily\footnotesize,
  every node/.append style={execute at begin node={\hyphenpenalty=10000\exhyphenpenalty=10000}},
  caja/.style={draw=guinda, fill=guinda!4, line width=0.6pt, rounded corners=1.5pt, align=center,
               minimum height=7.5mm, inner sep=2pt, text=black!85},
  flecha/.style={-{Stealth[length=1.8mm]}, line width=0.6pt, guinda},
  salto/.style={-{Stealth[length=1.8mm]}, line width=0.6pt, guinda, rounded corners=4pt},
  suma/.style={circle, draw=guinda, fill=white, line width=0.6pt, inner sep=0pt, minimum size=4.2mm,
               path picture={\draw[guinda, line width=0.6pt]
                 (path picture bounding box.north) -- (path picture bounding box.south)
                 (path picture bounding box.west) -- (path picture bounding box.east);}},
  region/.style={draw=guinda, dashed, line width=0.6pt, rounded corners=3pt},
  titulo/.style={font=\sffamily\small\bfseries},
  rotulo/.style={font=\sffamily\scriptsize, text=black!60}
]
\def\xR{3.45} \def\xV{10.95} \def\ancho{64mm} \def\interno{52mm}

% ---------------------------------------------------------------- ResNet
\node[titulo] at (\xR,0) {Red convolucional residual (ResNet)};
\node[caja, minimum width=\ancho] (r1) at (\xR,-0.9) {Imagen de entrada};
\node[caja, minimum width=\ancho] (r2) at (\xR,-2.0) {Convolución 7\,$\times$\,7\\ + normalización + ReLU};
\node[caja, minimum width=\ancho] (r3) at (\xR,-3.1) {Pooling máximo};
\draw[region] (\xR-3.2,-3.75) rectangle (\xR+3.2,-8.35);
\node[titulo] at (\xR,-4.1) {Bloque residual ($\times N$)};
\node[caja, minimum width=\interno] (r4) at (\xR,-5.1) {Convolución 3\,$\times$\,3\\ + normalización + ReLU};
\node[caja, minimum width=\interno] (r5) at (\xR,-6.3) {Convolución 3\,$\times$\,3\\ + normalización};
\node[suma] (rs) at (\xR,-7.2) {};
\node[caja, minimum width=20mm] (r6) at (\xR,-7.85) {ReLU};
\node[caja, minimum width=\ancho] (r7) at (\xR,-9.05) {Pooling promedio global};
\node[caja, minimum width=\ancho] (r8) at (\xR,-9.95) {Capa totalmente conectada};
\node[caja, minimum width=\ancho] (r9) at (\xR,-10.85) {Predicción de clase};
\draw[flecha] (r1) -- (r2); \draw[flecha] (r2) -- (r3); \draw[flecha] (r3) -- (r4);
\draw[flecha] (r4) -- (r5); \draw[flecha] (r5) -- (rs); \draw[flecha] (rs) -- (r6);
\draw[flecha] (r6) -- (r7); \draw[flecha] (r7) -- (r8); \draw[flecha] (r8) -- (r9);
% Conexión de salto: la entrada del bloque se suma a la salida de las convoluciones
\draw[salto] (\xR,-4.45) -- (\xR-2.95,-4.45) |- (rs.west);

% ---------------------------------------------------------------- ViT
\node[titulo] at (\xV,0) {Vision Transformer (ViT)};
\node[caja, minimum width=\ancho] (v1) at (\xV,-0.9) {Imagen de entrada};
\node[caja, minimum width=\ancho] (v2) at (\xV,-1.95) {División en parches de 16\,$\times$\,16 píxeles};
\node[caja, minimum width=\ancho, minimum height=10.5mm] (v3) at (\xV,-3.15)
  {Proyección lineal de los parches\\ + token [CLS] + embedding posicional};
\draw[region] (\xV-3.2,-3.95) rectangle (\xV+3.2,-9.3);
\node[titulo] at (\xV,-4.3) {Codificador Transformer ($\times L$)};
\node[caja, minimum width=\interno] (v4) at (\xV,-5.1) {Normalización de capa};
\node[caja, minimum width=\interno] (v5) at (\xV,-6.0) {Autoatención multicabeza};
\node[suma] (vs1) at (\xV,-6.8) {};
\node[caja, minimum width=\interno] (v6) at (\xV,-7.6) {Normalización de capa};
\node[caja, minimum width=\interno] (v7) at (\xV,-8.5) {MLP};
\node[suma] (vs2) at (\xV,-9.3) {};
\node[caja, minimum width=\ancho] (v8) at (\xV,-9.95) {Cabeza MLP sobre el token [CLS]};
\node[caja, minimum width=\ancho] (v9) at (\xV,-10.85) {Predicción de clase};
\draw[flecha] (v1) -- (v2); \draw[flecha] (v2) -- (v3); \draw[flecha] (v3) -- (v4);
\draw[flecha] (v4) -- (v5); \draw[flecha] (v5) -- (vs1); \draw[flecha] (vs1) -- (v6);
\draw[flecha] (v6) -- (v7); \draw[flecha] (v7) -- (vs2); \draw[flecha] (vs2) -- (v8);
\draw[flecha] (v8) -- (v9);
% Conexiones residuales del bloque
\draw[salto] (\xV,-4.6) -- (\xV+2.95,-4.6) |- (vs1.east);
\draw[salto] (\xV,-7.1) -- (\xV+2.95,-7.1) |- (vs2.east);

% Separador
\draw[black!35, line width=0.6pt] (7.2,0.2) -- (7.2,-11.25);
\end{tikzpicture}
\notafig{La red convolucional extrae características mediante bloques residuales, mientras que el Vision Transformer divide la imagen en parches y aplica autoatención sobre la secuencia resultante. Las flechas laterales son conexiones de salto, cuya salida se suma ($\oplus$) a la del bloque; $N$ y $L$ son los números de bloques. El tamaño de parche de 16~×~16 píxeles corresponde al modelo base de Dosovitskiy et al. (2021); el codificador de imágenes de CLIP ViT-B/32 emplea parches de 32~×~32 píxeles.}{Elaboración propia, adaptada de He et al. (2016) y Dosovitskiy et al. (2021).}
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
\begin{tikzpicture}[
  font=\sffamily\footnotesize,
  every node/.append style={execute at begin node={\hyphenpenalty=10000\exhyphenpenalty=10000}},
  caja/.style={draw=guinda, fill=guinda!4, line width=0.6pt, rounded corners=1.5pt, align=center,
               text width=19mm, minimum height=10mm, inner sep=2pt, text=black!85},
  ancha/.style={caja, text width=28mm},
  entrada/.style={caja, fill=white},
  union/.style={caja, fill=guinda!14, text width=28mm},
  flecha/.style={-{Stealth[length=1.8mm]}, line width=0.6pt, guinda},
  titulo/.style={font=\sffamily\small\bfseries}
]
\def\yA{-1.0} \def\yB{-2.5} \def\yC{-4.0} \def\yD{-5.5} \def\yE{-6.9}
% par{x}{prefijo}{y}{texto izquierdo}{texto derecho}: dos cajas, una por modalidad
\newcommand{\pareja}[6]{%
  \node[#6] (#2i) at (#1-1.15,#3) {#4};
  \node[#6] (#2d) at (#1+1.15,#3) {#5};
}
% A) Fusión temprana: se unen los rasgos antes del modelo
\node[titulo] at (2.35,0) {A) Fusión temprana};
\pareja{2.35}{ta}{\yA}{Entrada\\ visual}{Entrada\\ textual}{entrada}
\pareja{2.35}{tb}{\yB}{Rasgos\\ visuales}{Rasgos\\ textuales}{caja}
\node[union] (tc) at (2.35,\yC) {Concatenación de rasgos};
\node[ancha] (td) at (2.35,\yD) {Modelo único};
\node[ancha, minimum height=8mm] (te) at (2.35,\yE) {Salida};
% B) Fusión intermedia: se unen las representaciones dentro del modelo
\node[titulo] at (7.25,0) {B) Fusión intermedia};
\pareja{7.25}{ia}{\yA}{Entrada\\ visual}{Entrada\\ textual}{entrada}
\pareja{7.25}{ib}{\yB}{Codificador\\ visual}{Codificador\\ textual}{caja}
\node[union] (ic) at (7.25,\yC) {Atención cruzada entre modalidades};
\node[ancha] (id) at (7.25,\yD) {Representación multimodal};
\node[ancha, minimum height=8mm] (ie) at (7.25,\yE) {Salida};
% C) Fusión tardía: se unen las predicciones de cada modalidad
\node[titulo] at (12.15,0) {C) Fusión tardía};
\pareja{12.15}{la}{\yA}{Entrada\\ visual}{Entrada\\ textual}{entrada}
\pareja{12.15}{lb}{\yB}{Modelo\\ visual}{Modelo\\ textual}{caja}
\pareja{12.15}{lc}{\yC}{Predicción\\ visual}{Predicción\\ textual}{caja}
\node[union] (ld) at (12.15,\yD) {Combinación de predicciones};
\node[ancha, minimum height=8mm] (le) at (12.15,\yE) {Salida};

% Flujos
\foreach \c in {t,i,l} {
  \draw[flecha] (\c ai) -- (\c bi); \draw[flecha] (\c ad) -- (\c bd);
}
\draw[flecha] (tbi.south) -- (tc.north -| tbi.south); \draw[flecha] (tbd.south) -- (tc.north -| tbd.south);
\draw[flecha] (tc) -- (td); \draw[flecha] (td) -- (te);
\draw[flecha] (ibi.south) -- (ic.north -| ibi.south); \draw[flecha] (ibd.south) -- (ic.north -| ibd.south);
\draw[flecha] (ic) -- (id); \draw[flecha] (id) -- (ie);
\draw[flecha] (lbi) -- (lci); \draw[flecha] (lbd) -- (lcd);
\draw[flecha] (lci.south) -- (ld.north -| lci.south); \draw[flecha] (lcd.south) -- (ld.north -| lcd.south);
\draw[flecha] (ld) -- (le);
% Separadores
\draw[black!35, line width=0.6pt] (4.8,0.25) -- (4.8,-7.4);
\draw[black!35, line width=0.6pt] (9.7,0.25) -- (9.7,-7.4);
\end{tikzpicture}
\notafig{Se contrastan la fusión temprana, la fusión intermedia basada en mecanismos de atención y la fusión tardía por combinación de predicciones. Los recuadros sombreados marcan el punto en que se unen las modalidades.}{Elaboración propia, adaptada de Baltrušaitis et al. (2019) y Yin et al. (2024).}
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

La investigación es de tipo aplicada y de carácter tecnológico, ya que busca resolver un problema concreto mediante el diseño y la implementación de una solución tecnológica, y se inscribe en el paradigma de la investigación en ciencias del diseño (design science research), orientado a construir y evaluar un artefacto, en este caso la plataforma, especificada en su arquitectura e implementada en un producto mínimo viable funcional (Hevner et al., 2004). El enfoque es mixto (Hernández-Sampieri y Mendoza, 2018), pues es cualitativo en el levantamiento de requisitos y en el análisis de las entrevistas, y cuantitativo en la medición de los indicadores sobre el PMV y en la consolidación de las valoraciones de la validación.

El nivel de investigación es propositivo, porque el estudio formula y fundamenta una propuesta de solución para la atención al cliente de los microemprendimientos; la fase de validación incorpora además un componente descriptivo. El diseño es no experimental y transversal (Hernández-Sampieri y Mendoza, 2018), porque no se manipulan variables sobre los participantes y el artefacto se evalúa en un único periodo, entre octubre y diciembre de 2026, mediante pruebas del PMV con el corpus de consultas, pruebas de carga, escenarios de calidad, la prueba de usabilidad del panel de configuración y el juicio de expertos. El despliegue en producción y la prueba de campo con clientes reales quedan fuera del alcance del estudio.

### Método de investigación y metodología de desarrollo de la solución

El desarrollo se organizó en fases sucesivas, cada una alineada con uno o más de los objetivos específicos planteados:

<!-- lista: enumerate [leftmargin=1.2cm,itemsep=6pt] -->
1. **Análisis del problema y levantamiento de requisitos.** A partir de entrevistas a microemprendedores y del análisis de historiales de conversación reales, se caracterizó el proceso actual de atención y se definieron los requisitos funcionales y de calidad de la plataforma.
2. **Diseño de la arquitectura general (OE1).** Se diseñó la arquitectura general, que integra el motor conversacional basado en generación aumentada por recuperación y el componente de visión por computador, con criterios de eficiencia y de despliegue en entornos de recursos limitados.
3. **Diseño detallado del módulo de personalización (OE2).** Se especificó el módulo que permite configurar el catálogo, los precios, las políticas de envío y el tono de comunicación sin requerir conocimientos técnicos. Su interfaz se representó primero en bocetos de baja fidelidad y luego en un prototipo navegable de alta fidelidad, con el que se revisó el flujo de configuración antes de implementarlo (Rudd et al., 1996).
4. **Diseño del componente multimodal (OE3).** Se definió el análisis de las imágenes de producto y la estrategia de fusión visual--textual que alimenta las recomendaciones.
5. **Construcción del PMV funcional (OE1 a OE3).** Se definieron las interfaces entre los componentes y el modelo de despliegue, y se implementaron en iteraciones cortas el motor conversacional con RAG, el componente de visión y el panel de configuración, desplegados en un entorno controlado. La fase terminó con la verificación del PMV: casos de prueba trazados a los requisitos, pruebas automatizadas, registro de defectos y verificación de la seguridad y del despliegue.
6. **Evaluación del artefacto (OE4).** Se evaluaron la arquitectura y el PMV mediante pruebas con el corpus de consultas, pruebas de carga, escenarios de calidad, la prueba de usabilidad del panel de configuración y el juicio de expertos.
7. **Análisis de resultados y conclusiones.** Se verificó el cumplimiento de los criterios de validación, se interpretaron los hallazgos y se formularon las conclusiones y recomendaciones.
<!-- fin de lista -->

Las fases 2 a 5 corresponden a la construcción del artefacto y la fase 6, a su evaluación. Si algún criterio de validación no se cumple, el diseño y el PMV se ajustan y se vuelven a evaluar, siguiendo el ciclo de construcción y evaluación propio de la investigación en ciencias del diseño (Hevner et al., 2004). La Figura~\ref{fig:metodo} representa este flujo, junto con el producto que se obtiene en cada fase.

#### Marco de trabajo para la construcción del PMV

La construcción del PMV (fase 5) se organizó con Scrum Solo, una adaptación de Scrum para proyectos de software que desarrolla una sola persona (Pagotto et al., 2016). Scrum está pensado para equipos en los que el dueño del producto, el Scrum Master y los desarrolladores son personas distintas (Schwaber y Sutherland, 2020), una división que no existe en una investigación individual. Scrum Solo conserva el trabajo en sprints, la pila del producto y la pila del sprint, y reparte las responsabilidades entre el desarrollador, el cliente o dueño del producto, un orientador que acompaña el proceso y un grupo de validación formado por usuarios que evalúan el producto (Pagotto et al., 2016).

En esta investigación, el investigador asumió el desarrollo y la gestión del producto, el asesor cumplió el papel de orientador y los microemprendimientos de M1 formaron el grupo de validación. Los requisitos obtenidos en la fase 1 conformaron la pila del producto, que se desarrolló en sprints de hasta dos semanas; al cierre de cada sprint, el incremento se revisó con el asesor y, cuando correspondía, con el grupo de validación. Los sprints ocurrieron dentro del ciclo de construcción y evaluación de la Figura~\ref{fig:metodo}, de modo que Scrum Solo ordenó el trabajo de la fase 5 dentro del método de investigación.

#### Modelos considerados para el PMV

El PMV usa modelos preentrenados, accesibles mediante interfaces de programación, y les entrega el conocimiento del negocio por recuperación, de modo que no hace falta reentrenarlos cada vez que cambia el catálogo (Gao et al., 2023). Para la generación de respuestas y el análisis de las imágenes se compararon modelos multimodales de visión y lenguaje de Google y de OpenAI, con versiones vigentes durante la evaluación: Gemini 3.5 Flash-Lite (Gemini Team, 2023) y GPT-6 Luna (OpenAI, 2026), que procesan texto e imagen en una misma consulta. Para la recuperación sobre el catálogo se consideró el modelo de representaciones vectoriales multilingüe E5 (Wang et al., 2024), que admite consultas en español, y CLIP (Radford et al., 2021), que representa imágenes y textos en un mismo espacio y permite buscar productos a partir de una fotografía. La elección final se hizo con el subconjunto de desarrollo del corpus: cada combinación se comparó por su tiempo de respuesta, su costo por conversación y la proporción de consultas que resuelve, que son los mismos indicadores de D1 y D3.

```latex
\begin{figure}[!htbp]
\centering
\caption{Método de investigación: fases, productos y ciclo de construcción y evaluación}
\label{fig:metodo}
\begin{tikzpicture}[
  font=\sffamily\footnotesize,
  node distance=3.8mm,
  every node/.append style={execute at begin node={\hyphenpenalty=10000\exhyphenpenalty=10000}},
  fase/.style={draw=black!70, fill=black!7, rounded corners=2pt, text width=64mm,
               minimum height=10mm, align=center, inner sep=3pt, line width=0.6pt},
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
      {\scriptsize Sprints de Scrum Solo, despliegue y verificación}};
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

La población está constituida por el conjunto de microemprendimientos peruanos que venden sus productos a través de redes sociales y aplicaciones de mensajería y que enfrentan el problema descrito. Para el estudio se consideraron tres muestras intencionales, es decir, no probabilísticas (Hernández-Sampieri y Mendoza, 2018), que se tomaron entre octubre y diciembre de 2026:

<!-- lista: itemize [leftmargin=1.2cm,itemsep=6pt] -->
- **M1. Microemprendimientos:** entre cinco y ocho microemprendimientos de Lima Metropolitana pertenecientes a rubros con alto componente visual, como moda, calzado y accesorios, hasta alcanzar la saturación de la información (Hernández-Sampieri y Mendoza, 2018). Participaron en el levantamiento de requisitos, en noviembre de 2026, y, como grupo de validación, en la prueba de usabilidad del panel de configuración del PMV, en diciembre de 2026.
- **M2. Corpus de consultas:** consultas de preventa extraídas de los historiales de conversación facilitados por los microemprendimientos de M1, previo consentimiento informado y anonimización de los datos personales, conforme a la Ley N.º~29733 (Congreso de la República del Perú, 2011). Se reunió entre noviembre y diciembre de 2026 y sirvió para construir los escenarios de calidad y para medir, al ejecutarlo en el PMV, los indicadores de resolución de consultas. Su tamaño se calculó con la fórmula para estimar una proporción, n = z\textsuperscript{2}p(1 $-$ p)/e\textsuperscript{2} (Cochran, 1977), con un nivel de confianza de 95% (z = 1.96) y p = 0.5, que da el tamaño más conservador. Con un error de 5%, la evaluación de D3.1 requiere al menos 385 consultas; con un error de 10%, la de D3.2 requiere al menos 97 consultas con imagen. Como el 20% del corpus se reservó para el desarrollo, el corpus debía reunir al menos 482 consultas, de las cuales al menos 122 incluyeran una imagen.
- **M3. Panel de expertos:** cinco especialistas en arquitectura de software, inteligencia artificial y comercio electrónico, que evaluaron el diseño del artefacto en diciembre de 2026, una vez construido el PMV. El número se ubica dentro del rango de tres a diez expertos recomendado para estimar la validez de contenido (Lynn, 1986).
<!-- fin de lista -->

El muestreo intencional se justifica por las condiciones del estudio, que requieren tanto negocios representativos del perfil de interés como especialistas capaces de evaluar la calidad de la propuesta.

Las unidades de análisis son el microemprendimiento, en M1; la consulta de preventa, en M2; y el experto, en M3. En las pruebas del PMV, la unidad de análisis es cada consulta del subconjunto de evaluación.

Para que la evaluación no usara las mismas consultas con las que se ajustó el PMV, el corpus se dividió en dos subconjuntos mediante una partición estratificada por tipo de consulta, que conservó en ambos la proporción de consultas con imagen (Raschka, 2018). El subconjunto de desarrollo, con el 20% de las consultas, se usó para elegir los modelos y ajustar las instrucciones y la recuperación; el de evaluación, con el 80% restante, se reservó para medir los indicadores de D1 y D3 una sola vez, con la versión final del PMV.

### Fuente de datos

La fuente de datos es principalmente primaria, ya que parte del estudio consiste en obtener los datos de forma directa: las entrevistas a microemprendedores durante el levantamiento de requisitos, las valoraciones recogidas en el juicio de expertos y los registros de ejecución del PMV (tiempos de respuesta, conversaciones atendidas y consumo de los modelos) obtenidos durante las pruebas. Esta fuente se complementa con fuentes secundarias, como los conjuntos de datos públicos de recomendación conversacional que sustentan las decisiones de diseño y las estadísticas oficiales empleadas para caracterizar el contexto del problema (CAPECE, 2025; PRODUCE, 2025).

### Técnicas e instrumentos

Las técnicas e instrumentos se seleccionaron en función de los indicadores definidos en la Tabla~\ref{tab:operacionalizacion}:

<!-- lista: itemize [leftmargin=1.2cm,itemsep=6pt] -->
- **Entrevista semiestructurada**, aplicada a M1 mediante una guía de entrevista (Anexo~A), para caracterizar el proceso actual de atención y obtener los requisitos de la plataforma.
- **Pruebas de verificación**, aplicadas al PMV mediante una matriz de trazabilidad entre requisitos y casos de prueba, casos de prueba con su resultado esperado y observado, y un registro de defectos, según la estructura de documentación de pruebas de la norma ISO/IEC/IEEE 29119-3 (ISO, 2021), para comprobar que el PMV cumple su especificación antes de evaluarlo con el corpus y con los participantes; la seguridad se verificó con las categorías de la guía de pruebas de OWASP (OWASP Foundation, 2020).
- **Análisis documental**, aplicado a M2 mediante una ficha de registro y codificación de consultas (Anexo~B), para clasificar las consultas de preventa por tipo. Esta técnica se aplicó también a la especificación de la arquitectura y al panel de configuración del PMV, mediante una matriz de trazabilidad y una lista de verificación, para medir los indicadores D1.1, D1.2 y D2.1.
- **Prueba funcional con el corpus**, aplicada al subconjunto de evaluación de M2 mediante un protocolo de casos de prueba y una ficha de evaluación de respuestas (Anexo~C), para medir los indicadores D3.1 y D3.2; la prueba se repitió con el componente de visión desactivado para obtener D3.3. Antes de la prueba, para cada consulta se registró la respuesta de referencia a partir del catálogo del negocio, y el microemprendedor de M1 la confirmó. Cada respuesta del PMV se calificó como correcta o incorrecta frente a esa referencia, con los criterios del Anexo~C. Por el volumen de respuestas, que resulta de ejecutar cinco veces cada consulta, la calificación la realizó un modelo de lenguaje empleado como juez, Claude Opus 5.5 (Anthropic, 2026), una técnica cuyo acuerdo con evaluadores humanos se ha documentado en tareas de anotación de textos y de evaluación de respuestas de asistentes conversacionales (Gilardi et al., 2023; Zheng et al., 2023). Como estos jueces pueden favorecer, por ejemplo, las respuestas más extensas (Zheng et al., 2023), el juez calificó cada respuesta por separado y con criterios cerrados, sin comparar respuestas entre sí, y recibió las respuestas en un lote ciego, sin saber qué configuración las generó. Un evaluador humano calificó por separado, sin ver la calificación del juez, una muestra aleatoria de 100 respuestas estratificada por tipo de consulta. El juez se acepta si el acuerdo entre ambos, medido con el coeficiente kappa de Cohen (1960), es de al menos 0.61, nivel considerado sustancial (Landis y Koch, 1977); en las respuestas de la muestra prevalece la calificación humana.
- **Prueba de carga**, aplicada al PMV mediante scripts que generan conversaciones simultáneas y registran el tiempo, el número de conversaciones atendidas y el consumo de los modelos, para medir los indicadores D1.3 a D1.5.
- **Juicio de expertos**, aplicado a M3 mediante una ficha de validación (Anexo~D), en la que cada experto valora la pertinencia, coherencia, suficiencia y factibilidad del diseño de la arquitectura (indicador D4.1), siguiendo el procedimiento de cuantificación de la validez de contenido por criterio de jueces (Escurra, 1988).
- **Evaluación basada en escenarios de calidad**, adaptada del método ATAM (Kazman et al., 2000), mediante una plantilla de escenarios y un árbol de utilidad (Anexo~E), para medir los indicadores D4.2 y D4.3; los escenarios de eficiencia se contrastaron con los valores de D1.3 a D1.5 medidos en el PMV.
- **Prueba de usabilidad**, aplicada a M1 sobre el panel de configuración del PMV mediante el cuestionario System Usability Scale, SUS (Brooke, 1996), en la versión en español validada por Sevilla-Gonzalez et al. (2020) (Anexo~F), para medir el indicador D2.5; durante la prueba se registraron además las tareas completadas, los errores y el tiempo de cada participante al configurar un agente (indicadores D2.2 a D2.4). En su validación con 88 usuarios, esa versión obtuvo un alfa de Cronbach de 0.812 (Sevilla-Gonzalez et al., 2020). Dado el tamaño reducido de M1, la confiabilidad del cuestionario se sustenta en ese valor publicado, y el alfa calculado con las respuestas de M1 se informa solo como referencia.
<!-- fin de lista -->

### Método de análisis de datos

Las entrevistas se analizaron mediante codificación temática (Braun y Clarke, 2006), con el fin de identificar las tareas, las dificultades y los requisitos del proceso de atención. Las consultas del corpus se clasificaron por tipo (disponibilidad, características, precio, recomendación y consulta con imagen) y se analizaron con estadística descriptiva (frecuencias y porcentajes). Un modelo de lenguaje puede dar respuestas distintas a una misma entrada, y fijar la temperatura en cero reduce esa variación, aunque no la elimina (Ouyang et al., 2025). Por eso, todas las pruebas del PMV se ejecutaron con la misma versión del modelo, la misma temperatura, las mismas instrucciones y la misma configuración de recuperación, y cada consulta se ejecutó cinco veces; los indicadores se informan con su media y su desviación estándar. Los tiempos de respuesta, la capacidad y el costo por conversación medidos en el PMV se resumieron con su promedio, su mínimo y su máximo. La validez del artefacto se cuantificó con el coeficiente V de Aiken (Aiken, 1985), y se consideró válido cada criterio que obtuvo un valor igual o superior a 0.80 (Escurra, 1988); la usabilidad del panel de configuración se midió con el puntaje SUS, que se contrastó con el valor de referencia de 68 (Sauro y Lewis, 2016); y el cumplimiento de los escenarios de calidad se expresó como el porcentaje de escenarios de importancia alta satisfechos. Finalmente, el cumplimiento de cada objetivo se determinó comparando estos resultados con los criterios de validación establecidos en la sección~\ref{subsec:criterios}.

```latex
%==============================================================================
%  CAPITULO III
%==============================================================================
```
# Desarrollo del trabajo de investigación

Este capítulo presenta el desarrollo de la plataforma, siguiendo las fases del método de la Figura~\ref{fig:metodo}. La sección~\ref{sec:requisitos} corresponde a la fase 1 y especifica los requisitos de la plataforma. Las secciones~\ref{sec:arquitectura}, \ref{sec:personalizacion} y~\ref{sec:multimodal} corresponden a las fases 2 a 4, en las que se diseñan la arquitectura general (OE1), el módulo de personalización sin código (OE2) y el componente multimodal de análisis de imágenes (OE3). Las secciones~\ref{sec:construccion} y~\ref{sec:verificacion} corresponden a la fase 5: la primera describe la construcción del producto mínimo viable (PMV) funcional que implementa la arquitectura, y la segunda, las pruebas técnicas que cierran esa fase antes de la evaluación del artefacto. Además de las decisiones de diseño, se especifican la pila tecnológica, el modelo de datos, las interfaces entre componentes, los algoritmos de recuperación y fusión, y el despliegue, con el detalle necesario para reproducir el artefacto.

Cada fase se dio por terminada cuando su producto estuvo completo y documentado. La Tabla~\ref{tab:fases} indica, para cada fase, el producto obtenido, la evidencia de su cierre y la sección donde se presenta; las fases 6 y 7 se desarrollan en el Capítulo~IV.

```latex
\begingroup
\setstretch{1.0}\footnotesize
\setlength{\tabcolsep}{4pt}
\begin{longtable}{>{\raggedright\arraybackslash}p{3.0cm}
                  >{\raggedright\arraybackslash}p{3.8cm}
                  >{\raggedright\arraybackslash}p{4.2cm}
                  >{\raggedright\arraybackslash}p{2.3cm}}
\caption{Producto y evidencia de cierre de cada fase del método}
\label{tab:fases}\\
\hline
\textbf{Fase} & \textbf{Producto} & \textbf{Evidencia del cierre} & \textbf{Ubicación} \\
\hline
\endfirsthead
\caption[]{Producto y evidencia de cierre de cada fase del método (continuación)}\\
\hline
\textbf{Fase} & \textbf{Producto} & \textbf{Evidencia del cierre} & \textbf{Ubicación} \\
\hline
\endhead
\hline
\endfoot
1. Análisis del problema y levantamiento de requisitos & Proceso actual de atención caracterizado; corpus M2 codificado y particionado; requisitos funcionales y de calidad & Perfil de M1 y temas de las entrevistas (Tablas~\ref{tab:entrevistados} y~\ref{tab:temas}); composición del corpus (Tabla~\ref{tab:corpus}); requisitos RF01 a RF10 y RC01 a RC07 (Tablas~\ref{tab:requisitos} y~\ref{tab:escenarios}) & Sección~\ref{sec:requisitos}; Anexos A y B \\
2. Diseño de la arquitectura general (OE1) & Vista de capas, pila tecnológica, interfaces entre componentes, modelo de datos, configuración versionada y motor conversacional & Figuras~\ref{fig:arquitectura}, \ref{fig:clases}, \ref{fig:datos} y~\ref{fig:secuencia}; Tablas~\ref{tab:capas}, \ref{tab:stack}, \ref{tab:diccionario} y~\ref{tab:parametros} & Sección~\ref{sec:arquitectura}; Anexo H \\
3. Diseño del módulo de personalización (OE2) & Modelo de configuración del negocio, prototipo navegable y panel de configuración del PMV & Parámetros configurables (Tabla~\ref{tab:configuracion}); bocetos, prototipo y pantallas del PMV (Figuras~\ref{fig:bocetos}, \ref{fig:prototipo} y~\ref{fig:panel}) & Sección~\ref{sec:personalizacion} \\
4. Diseño del componente multimodal (OE3) & Rutas de análisis de la fotografía y estrategia de fusión de rankings & Figuras~\ref{fig:multimodal} y~\ref{fig:rrf}; esquema de la descripción y ejemplo de la fusión RRF (Tablas~\ref{tab:esquema} y~\ref{tab:rrf}) & Sección~\ref{sec:multimodal}; Anexo H \\
5. Construcción del PMV funcional (OE1 a OE3) & PMV desplegado con sus canales y verificado & Rutas y despliegue (Tabla~\ref{tab:rutas} y Figura~\ref{fig:despliegue}); sprints (Tabla~\ref{tab:sprints}); pruebas automatizadas, verificación del despliegue e indicadores de diseño (Tablas~\ref{tab:pruebas}, \ref{tab:despliegue_verif} y~\ref{tab:acoplamiento}) & Secciones~\ref{sec:construccion} y~\ref{sec:verificacion} \\
6. Evaluación del artefacto (OE4) & Indicadores D1 a D4 medidos & Resultados de las pruebas con el corpus y de carga, de la prueba de usabilidad y de la evaluación por expertos & Capítulo~IV \\
7. Análisis de resultados y conclusiones & Contraste de los indicadores con sus criterios y respuesta a los problemas & Cumplimiento de los criterios de validación y discusión de resultados & Capítulo~IV \\
\end{longtable}
\endgroup
\vspace{-6pt}
\notatab{Las fases son las del método de la Figura~\ref{fig:metodo}.}{Elaboración propia.}

%------------------------------------------------------------------------------
```
## Análisis del problema y levantamiento de requisitos {#sec:requisitos}

### Caracterización del proceso actual de atención {#subsec:caracterizacion}

Se entrevistó a los dueños de cinco microemprendimientos de Lima Metropolitana que venden ropa de mujer, ropa infantil y peluches por Facebook Marketplace y WhatsApp (M1), con la guía del Anexo~A. Las entrevistas se realizaron entre el 2 y el 6 de noviembre de 2026, de forma presencial o por videollamada, y duraron entre 38 y 55 minutos. Todos los participantes dieron su consentimiento informado, por escrito o de forma verbal grabada, y autorizaron la grabación; sus respuestas se registraron en apuntes estructurados según los bloques de la guía. Un sexto negocio, previsto inicialmente, no completó la entrevista y se excluyó del estudio. La Tabla~\ref{tab:entrevistados} resume el perfil de cada negocio y los datos de atención que alimentan los criterios de D1.

```latex
\begin{table}[!htbp]
\centering
\caption{Perfil de los microemprendimientos entrevistados (M1)}
\label{tab:entrevistados}
\setstretch{1.0}\footnotesize\setlength{\tabcolsep}{4pt}
\begin{tabular}{>{\raggedright\arraybackslash}p{0.8cm} >{\raggedright\arraybackslash}p{2.1cm} >{\raggedright\arraybackslash}p{2.3cm} >{\centering\arraybackslash}p{1.6cm} >{\centering\arraybackslash}p{0.8cm} >{\centering\arraybackslash}p{0.8cm} >{\centering\arraybackslash}p{1.5cm} >{\centering\arraybackslash}p{1.2cm}}
\hline
\textbf{Cód.} & \textbf{Rubro} & \textbf{Canales de venta} & \textbf{Conv./día} & \textbf{$\lambda$} & \textbf{$W$} & \textbf{Atención} & \textbf{Con foto} \\
\hline
N1 & Ropa de mujer (taller propio) & Facebook Marketplace y WhatsApp & 35 & 11 & 12 & 7.5 & 20\,\% \\
N2 & Peluches y ropa infantil & Facebook Marketplace y WhatsApp & 25 & 8 & 14 & 8.0 & 20\,\% \\
N3 & Ropa de mujer casual & Facebook Marketplace y WhatsApp & 30 & 10 & 11 & 6.5 & 20\,\% \\
N4 & Ropa de mujer de temporada & Facebook Marketplace, Instagram y WhatsApp & 40 & 13 & 10 & 6.0 & 30\,\% \\
N5 & Ropa de mujer urbana & Facebook Marketplace y WhatsApp & 28 & 9 & 13 & 7.0 & 30\,\% \\
\hline
\end{tabular}
\notatab{Conv./día = conversaciones nuevas de clientes en un día normal; $\lambda$ = conversaciones nuevas en la hora de mayor demanda; $W$ = duración media de una conversación, en minutos; Atención = minutos que el dueño dedica a responder una conversación; Con foto = porcentaje de conversaciones en las que, según el dueño, el cliente envía una fotografía. Los valores son los que informó cada dueño en la entrevista.}{Elaboración propia.}
\end{table}
```

Los negocios reciben entre 25 y 40 conversaciones nuevas al día, y en cuatro de ellos una sola persona responde los mensajes, además de confeccionar las prendas o repartir los pedidos. La mayor demanda la registró el negocio N4, con $\lambda = 13$ conversaciones por hora, entre el jueves y el sábado por la noche; la duración media de una conversación es $W = 12.0$ minutos y el dueño dedica, en promedio, 7.0 minutos a atender cada una. Todos venden por Facebook Marketplace, donde el cliente llega desde la publicación de un producto, y cierran la venta por WhatsApp.

La Figura~\ref{fig:bpmn} modela el proceso actual de atención con la notación BPMN 2.0 (Object Management Group [OMG], 2011), a partir de lo que relataron los dueños. El proceso depende de que el dueño esté libre para leer los mensajes: mientras confecciona, reparte o atiende a otro cliente, las consultas esperan, y cada respuesta exige revisar a mano el stock en la galería del celular, en notas o en el taller.

```latex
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
```

Los apuntes se analizaron mediante codificación temática (Braun y Clarke, 2006): se codificaron los fragmentos referidos a tareas, dificultades y herramientas, y los códigos se agruparon en los cinco temas de la Tabla~\ref{tab:temas}. Cada tema se tradujo en uno o más requisitos de la plataforma.

```latex
\begin{table}[!htbp]
\centering
\caption{Temas de la codificación de las entrevistas}
\label{tab:temas}
\setstretch{1.0}\footnotesize\setlength{\tabcolsep}{4pt}
\begin{tabular}{>{\raggedright\arraybackslash}p{3.2cm} >{\centering\arraybackslash}p{1.7cm} >{\raggedright\arraybackslash}p{5.4cm} >{\raggedright\arraybackslash}p{2.2cm}}
\hline
\textbf{Tema} & \textbf{Negocios} & \textbf{Lo que relatan los dueños} & \textbf{Requisitos} \\
\hline
Preguntas repetitivas de disponibilidad, talla, color y precio & 5 de 5 & Casi todas las conversaciones empiezan preguntando si el producto sigue disponible y en qué tallas o colores; para responder lo mismo, usan respuestas rápidas, mensajes guardados o el catálogo de WhatsApp Business & RF02, RF05 \\
Ventas perdidas por demora & 5 de 5 & Las consultas de la noche, de las horas pico o de cuando el dueño reparte pedidos se responden tarde, y parte de esos clientes compra en otra tienda & RF05, RC01, RC02 \\
Errores al informar stock o precio & 4 de 5 & Se confirmó una talla agotada o se cobró el precio unitario en lugar del precio por mayor, y hubo que corregirlo con el cliente & RF02, RF03 \\
Información del catálogo dispersa & 4 de 5 & Fotos en la galería del celular, tablas de medidas y de stock guardadas como imágenes, notas y respuestas rápidas, sin una lista con precio y stock al día & RF02, RF03, RF04 \\
Capturas e imágenes como referencia & 5 de 5 & El cliente envía la captura de una publicación, de la paleta de colores o de la tabla de stock, a veces con el modelo encerrado, para indicar qué quiere & RF06 \\
\hline
\end{tabular}
\notatab{Negocios = número de entrevistas en las que aparece el tema. Los requisitos son los de la Tabla~\ref{tab:requisitos}.}{Elaboración propia.}
\end{table}
```

Las entrevistas mostraron, además, una regla de precio que se repite en cinco de los cinco negocios: el precio baja cuando el cliente compra varias unidades, aun combinando modelos (por ejemplo, S/~27 la unidad y S/~24 desde tres unidades). En el PMV, esta regla se registra como una política del negocio, de modo que el agente la tiene disponible al responder.

Los dueños compartieron 462 capturas de pantalla de 223 conversaciones con clientes de Facebook Marketplace, de las que se extrajeron las consultas de preventa de texto. Las capturas se transcribieron con un modelo multimodal, con instrucciones fijas que anonimizan los datos personales conforme a la Ley N.º~29733 y codifican cada consulta según las reglas del Anexo~B; luego se revisó la transcripción. De las 396 consultas de texto transcritas se descartaron 18: 14 duplicadas, 2 que dependían de una imagen no adjunta, 1 que no era de preventa y 1 incompleta. Como esos historiales tenían pocas consultas con fotografía, los mismos negocios compartieron historiales adicionales de WhatsApp con fotos de clientes, que se transcribieron con las mismas instrucciones; de ambos se obtuvieron 122 consultas con imagen, de 106 conversaciones. El corpus reúne 500 consultas de preventa, de N1 a N5 (110, 56, 110, 114, 110, respectivamente). La Tabla~\ref{tab:corpus} muestra su composición y su partición estratificada en los subconjuntos de desarrollo y de evaluación. La Tabla~\ref{tab:muestra_corpus} presenta una muestra de las consultas de cada tipo.

La respuesta de referencia de cada consulta se escribió solo con el catálogo del negocio en la fecha de corte acordada con su dueño, el 7 o el 8 de noviembre de 2026, y no con la respuesta que dio la tienda. Cada dueño revisó una muestra de 20 de sus consultas con su respuesta de referencia y confirmó 89 de las 100; con sus correcciones y la revisión del precio de las variantes que tienen precio propio, se corrigieron 20 respuestas de referencia antes de la evaluación final, sin cambiar la partición.

```latex
\begin{table}[!htbp]
\centering
\caption{Composición del corpus de consultas (M2)}
\label{tab:corpus}
\setstretch{1.0}\small\setlength{\tabcolsep}{4pt}
\begin{tabular}{>{\raggedright\arraybackslash}p{3.7cm} >{\centering\arraybackslash}p{1.9cm} >{\centering\arraybackslash}p{1.4cm} >{\centering\arraybackslash}p{2.4cm} >{\centering\arraybackslash}p{2.4cm}}
\hline
\textbf{Tipo de consulta} & \textbf{Consultas} & \textbf{\%} & \textbf{Desarrollo} & \textbf{Evaluación} \\
\hline
Disponibilidad & 257 & 51.4 & 51 & 206 \\
Características & 47 & 9.4 & 9 & 38 \\
Precio & 70 & 14.0 & 14 & 56 \\
Recomendación & 4 & 0.8 & 1 & 3 \\
Consulta con imagen & 122 & 24.4 & 24 & 98 \\
\textbf{Total} & \textbf{500} & \textbf{100.0} & \textbf{99} & \textbf{401} \\
\hline
\end{tabular}
\notatab{Partición 20/80 estratificada por tipo de consulta, con semilla fija.}{Elaboración propia.}
\end{table}

\begin{table}[!htbp]
\centering
\caption{Muestra de consultas del corpus por tipo}
\label{tab:muestra_corpus}
\setstretch{1.0}\small\setlength{\tabcolsep}{4pt}
\begin{tabular}{>{\raggedright\arraybackslash}p{3.3cm} >{\centering\arraybackslash}p{1.6cm} >{\raggedright\arraybackslash}p{8.3cm}}
\hline
\textbf{Tipo de consulta} & \textbf{Negocio} & \textbf{Mensaje del cliente} \\
\hline
Disponibilidad & N3 & Hola. ¿Sigue estando disponible? \\
Disponibilidad & N4 & Que modelos tiene? \\
Características & N5 & Una consulta es muy delgada la tela? \\
Características & N4 & Que tela es? Precio en talla L \\
Precio & N1 & Precio en talla M \\
Precio & N2 & Y el papá con la mamá cuánto Esque los otro dos ya los tiene mi hija \\
Recomendación & N5 & Hola soy 32 de pantalón Creo que el L ya que lo Voy a meter al la secadora \\
Recomendación & N2 & Cual es el precio Para 6 años \\
Consulta con imagen & N4 & [foto] En las faldas con hebilla que colores tienes?? \\
Consulta con imagen & N1 & [foto] Quiero esto Quiero dos En colores diferentes \\
\hline
\end{tabular}
\notatab{Mensajes transcritos de forma literal, con la ortografía original del cliente; [foto] indica que el cliente envió una imagen junto con el texto. Ninguno contiene datos personales.}{Elaboración propia.}
\end{table}
```

Entre las consultas de texto, las de disponibilidad son las más frecuentes (68.0\,%), seguidas de las de precio. Buena parte de ellas, 192 consultas (38.4\,% del corpus), es el mensaje que Facebook Marketplace propone al cliente, «¿Sigue estando disponible?». En 365 de las 378 consultas de texto el cliente no nombra el producto, que es el de la publicación desde la que escribe; por eso, el caso de prueba de cada una incluye al final el título de esa publicación, que es lo que ve el vendedor. Las consultas de recomendación son casi inexistentes (4): los clientes llegan desde un producto concreto y no piden sugerencias. Además, 30 consultas (6.0\,%), 21 de ellas de N2, piden productos que no están en el catálogo del negocio; su respuesta de referencia indica que el producto no se ofrece, de modo que miden si el agente evita inventar productos.

En los historiales de Marketplace, las consultas con fotografía fueron solo 15 de 393 (3.8\,%), muy por debajo del 20 a 30\,% que estimaron los dueños. La diferencia se explica, al menos en parte, por el canal: en Marketplace la conversación nace de la publicación, que ya muestra la foto del producto, mientras que las capturas e imágenes de referencia que describieron los dueños circulan sobre todo por WhatsApp. Con los historiales de WhatsApp, las consultas con imagen llegaron a 122, el mínimo calculado en la sección de población y muestra: las 98 del subconjunto de evaluación dan a D3.2 un margen de error de 9.9\,%, dentro del 10\,% fijado, y las 401 consultas de evaluación dan a D3.1 un margen de 4.9\,%, dentro del 5\,% previsto.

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
RF03 & A partir de la fotografía de un producto, la plataforma propone su nombre, categoría, colores y características para que el microemprendedor los revise; varias fotografías, una por producto, pueden subirse y revisarse a la vez. & Personalización y visión & D2.2, D2.4 \\
RF04 & El microemprendedor configura las políticas de envío, el horario de atención, los medios de pago, las condiciones de cambio y el tono de comunicación del agente. & Personalización & D2.1 \\
RF05 & El agente responde consultas de disponibilidad, características, precio y recomendación con la información vigente del catálogo del negocio. & Motor conversacional & D3.1 \\
RF06 & El agente interpreta la imagen que envía el cliente y ofrece los productos del catálogo más parecidos. & Componente multimodal & D3.2, D3.3 \\
RF07 & El agente atiende por un chat web y por un bot de Telegram, y mantiene el contexto de cada conversación. & Canales & D1.1 \\
RF08 & La plataforma registra, por cada respuesta, el tiempo total y el de cada etapa, los tokens consumidos, el costo estimado y la versión de la configuración empleada. & Motor conversacional & D1.3, D1.5 \\
RF09 & Cuando el cliente decide comprar, pide hablar con una persona o consulta un dato que el agente no tiene, el agente deriva la conversación al dueño: le indica al cliente cómo contactar al negocio y avisa al dueño con un resumen y el acceso a la conversación. & Motor conversacional, avisos al dueño y canales & -- \\
RF10 & El agente muestra las fotografías de los productos que presenta y, cuando el cliente pide el catálogo, comparte el enlace a un catálogo web que la plataforma genera a partir de los productos registrados. & Motor conversacional, catálogo y canales & -- \\
\hline
RC01 & Eficiencia temporal: el tiempo medio de respuesta no supera los 10 segundos. & Arquitectura & D1.3 \\
RC02 & Capacidad: la plataforma atiende al menos la demanda pico de conversaciones simultáneas del negocio. & Arquitectura & D1.4 \\
RC03 & Costo: el costo por conversación es menor que el de la atención manual. & Arquitectura & D1.5 \\
RC04 & Modificabilidad: el proveedor de modelos, los modelos de representación y los canales se reemplazan sin modificar los demás componentes. & Arquitectura & D1.2 \\
RC05 & Usabilidad: el panel de configuración alcanza un puntaje SUS de al menos 68. & Personalización & D2.5 \\
RC06 & Reproducibilidad: la versión del modelo, la temperatura, las instrucciones y los parámetros de recuperación se fijan en archivos versionados y cada respuesta registra la configuración que la produjo. & Motor conversacional & D3.1 a D3.3 \\
RC07 & Protección de datos: cada negocio accede solo a su información, el corpus se anonimiza y los canales no conservan la identidad del cliente. & Arquitectura & D4.2 \\
\end{longtable}
\notatab{RF = requisito funcional; RC = requisito de calidad. Los indicadores se definen en la Tabla~\ref{tab:operacionalizacion}; RF09 y RF10 no tienen un indicador propio y se verifican con los casos de prueba de la sección~\ref{sec:verificacion}. RC06 responde a la variabilidad de las respuestas de los modelos de lenguaje aun con temperatura cero (Ouyang et al., 2025), y RC07, a la Ley N.º~29733 (Congreso de la República del Perú, 2011) y al requisito de proteger los datos de cada negocio en servicios compartidos (Xie et al., 2026).}{Elaboración propia.}
```

Para la evaluación del artefacto, los requisitos de calidad se expresan como escenarios de calidad, siguiendo el método ATAM (Kazman et al., 2000). Cada escenario describe la fuente y el estímulo que recibe el sistema, el entorno en que ocurre, el artefacto afectado, la respuesta esperada y la medida con que se comprueba, que coincide con un indicador del artefacto. La Tabla~\ref{tab:escenarios} presenta los siete escenarios con una prioridad inicial, expresada como el par (importancia, dificultad), con los niveles alto (A), medio (M) y bajo (B). El árbol de utilidad definitivo, con la prioridad acordada, y la verificación de cada escenario forman parte de la evaluación del artefacto (indicadores D4.2 y D4.3).

```latex
\newgeometry{left=1.5cm,right=1.5cm,top=2.5cm,bottom=2.5cm,footskip=0.8cm}
\begin{landscape}
\begingroup
\setstretch{1.0}\footnotesize
\setlength{\tabcolsep}{4pt}
\renewcommand{\arraystretch}{1.25}
\begin{longtable}{>{\raggedright\arraybackslash}p{2.0cm}
                  >{\raggedright\arraybackslash}p{4.0cm}
                  >{\raggedright\arraybackslash}p{3.6cm}
                  >{\raggedright\arraybackslash}p{2.65cm}
                  >{\raggedright\arraybackslash}p{4.0cm}
                  >{\raggedright\arraybackslash}p{4.3cm}
                  >{\centering\arraybackslash}p{1.55cm}}
\caption{Escenarios de calidad de la plataforma}
\label{tab:escenarios}\\
\hline
\textbf{Requisito} & \textbf{Fuente y estímulo} & \textbf{Entorno} & \textbf{Artefacto} & \textbf{Respuesta} & \textbf{Medida de la respuesta} & \textbf{Prioridad} \\
\hline
\endfirsthead
\caption[]{Escenarios de calidad de la plataforma (continuación)}\\
\hline
\textbf{Requisito} & \textbf{Fuente y estímulo} & \textbf{Entorno} & \textbf{Artefacto} & \textbf{Respuesta} & \textbf{Medida de la respuesta} & \textbf{Prioridad} \\
\hline
\endhead
\hline
\endfoot
RC01 Eficiencia temporal & Un cliente envía una consulta de preventa, con texto o con una fotografía & Operación normal, con el catálogo del negocio cargado & Motor conversacional y componente multimodal & El agente responde con la información vigente del catálogo & Tiempo medio de respuesta $\leq$ 10~s (D1.3) & (A, M) \\
RC02 Capacidad & Los clientes de un negocio abren conversaciones simultáneas & Hora de mayor demanda, en el servidor del PMV & Plataforma desplegada & El PMV atiende todas las conversaciones del nivel de demanda & Conversaciones simultáneas atendidas sin error y en $\leq$ 10~s, iguales o mayores que la demanda pico (D1.4) & (A, A) \\
RC03 Costo & El negocio atiende con el agente las conversaciones de un periodo & Operación normal, con los precios vigentes de los modelos y del servidor & Plataforma desplegada & Se registran los costos de uso de modelos e infraestructura & Costo por conversación menor que el de la atención manual (D1.5) & (A, M) \\
RC04 Modificabilidad & Un desarrollador reemplaza el proveedor de modelos, un modelo de representación o un canal & Mantenimiento de la plataforma & Componente reemplazado & El cambio se realiza sin modificar los demás componentes & Componentes reemplazables sin impacto en otros: 100\,\% (D1.2) & (A, M) \\
RC05 Usabilidad & Un microemprendedor sin formación técnica configura su negocio y su catálogo & Primer uso del panel, desde un teléfono móvil o una computadora & Panel de configuración & Completa las tareas de configuración sin ayuda & Puntaje SUS promedio $\geq$ 68 (D2.5) & (A, M) \\
RC06 Reproducibilidad & Un evaluador repite una corrida de evaluación & Evaluación con el corpus, con la configuración versionada & Motor conversacional y configuración & Cada respuesta se genera con la configuración fijada y registra su huella & El 100\,\% de las respuestas de una corrida comparten la huella de la configuración & (M, B) \\
RC07 Protección de datos & Un usuario de un negocio intenta acceder a los datos de otro; un cliente escribe por un canal externo & Operación normal, con varios negocios en la plataforma & Panel, base de datos y canales & Se deniega el acceso; el canal registra un seudónimo y no la identidad del cliente & Cero accesos a datos de otro negocio; identificadores de chat almacenados solo como seudónimo & (A, B) \\
\end{longtable}
\endgroup
\vspace{-6pt}
\notatab{Prioridad = (importancia para el negocio, dificultad de lograrla con la arquitectura), con niveles A = alto, M = medio y B = bajo. Es una propuesta inicial del autor, que se ajusta al construir el árbol de utilidad en la evaluación del artefacto. Los escenarios de importancia alta son el denominador de D4.2.}{Elaboración propia, con la estructura de escenarios de Kazman et al. (2000).}
\end{landscape}
\restoregeometry

%------------------------------------------------------------------------------
```
## Diseño de la arquitectura general de la plataforma (OE1) {#sec:arquitectura}

### Estilo arquitectónico y vista de capas {#subsec:capas}

La plataforma se diseñó como un monolito modular: una sola aplicación, desplegada en un único servidor, organizada en módulos con responsabilidades separadas que se comunican mediante interfaces explícitas. Esta forma permite operar la plataforma con los recursos de un servidor modesto, sin la infraestructura que exigiría distribuir los componentes en servicios independientes, y conserva a la vez la separación que requiere el requisito de modificabilidad (RC04). Las dependencias hacia servicios externos o reemplazables, es decir, el proveedor del modelo de lenguaje y los modelos de representación de textos e imágenes, se declaran como interfaces y se resuelven con adaptadores intercambiables, de modo que la lógica del agente no depende de ninguna implementación concreta.

La división en módulos sigue los dos marcos que sustentan los componentes del artefacto. Del sistema de recomendación conversacional se toman sus tres componentes desacoplados (Gao et al., 2021): los canales cumplen el papel de la interfaz con el usuario; el motor conversacional, el de la estrategia conversacional; y la recuperación sobre el catálogo, junto con el componente multimodal, el del motor de recomendación. Del enfoque RAG se toma la secuencia de recuperación, aumento del contexto y generación (Gao et al., 2023), que el motor conversacional ejecuta en cada respuesta. A estos módulos se suman el panel de configuración, por el que el negocio aporta el conocimiento que el motor recupera; los avisos al dueño, que le entregan las conversaciones en las que el cliente decide comprar o necesita a una persona; las cuentas y sesiones, que aíslan la información de cada negocio; y el registro de métricas.

La Figura~\ref{fig:arquitectura} organiza estos módulos en cinco capas. Cada capa usa solo los servicios de la capa inmediatamente inferior, y el rótulo entre capas indica el mecanismo de comunicación: los usuarios llegan por HTTPS o por Telegram; los canales invocan a los servicios mediante rutas HTTP de FastAPI; los servicios usan los componentes de inteligencia artificial a través de interfaces de Python; y todos los componentes persisten su información en la base de datos o en archivos. La Tabla~\ref{tab:capas} resume la responsabilidad y la tecnología de cada capa, y la sección en la que se detallan sus componentes.

```latex
\begin{figure}[!htbp]
\centering
\caption{Arquitectura en capas de la plataforma}
\label{fig:arquitectura}
\begin{tikzpicture}[
  font=\sffamily\scriptsize,
  every node/.append style={execute at begin node={\hyphenpenalty=10000\exhyphenpenalty=10000}},
  banda/.style={rounded corners=5pt, draw=black!25, line width=0.5pt},
  ficha/.style={draw=black!30, fill=white, rounded corners=3pt, minimum width=30mm,
                minimum height=18.5mm, line width=0.5pt},
  texto/.style={align=center, text width=29mm, anchor=north, inner sep=0pt, text=tinta},
  titulo/.style={font=\sffamily\scriptsize\bfseries, text=tinta, anchor=north west},
  enlace/.style={{Stealth[length=1.6mm]}-{Stealth[length=1.6mm]}, line width=0.8pt, tinta!70},
  rotulo/.style={font=\sffamily\tiny, text=black!65, anchor=west}
]
% ficha{x}{y}{pictograma}{nombre}{técnica}
\newcommand{\ficha}[5]{%
  \node[ficha] at (#1,#2) {};
  \pic at (#1,#2+0.52) {#3};
  \node[texto] at (#1,#2+0.14) {{\bfseries #4}\\[1pt]{\tiny\color{black!60}#5}};
}
\def\cA{1.87} \def\cB{5.21} \def\cC{8.56} \def\cD{11.9}
\def\an{13.78}

% Capas (de abajo hacia arriba): alto 2.5 cm, separación 0.45 cm.
\fill[capadatos, banda] (0,0) rectangle (\an,2.5);
\node[titulo] at (0.12,2.45) {5. Datos};
\fill[capaia, banda] (0,2.95) rectangle (\an,5.45);
\node[titulo] at (0.12,5.4) {4. Inteligencia artificial};
\fill[capaaplicacion, banda] (0,5.9) rectangle (\an,8.4);
\node[titulo] at (0.12,8.35) {3. Servicios de la aplicación (FastAPI)};
\fill[capacanales, banda] (0,8.85) rectangle (\an,11.35);
\node[titulo] at (0.12,11.3) {2. Canales y presentación};
\fill[capausuarios, banda] (0,11.8) rectangle (\an,14.3);
\node[titulo] at (0.12,14.25) {1. Usuarios};

% 1. Usuarios
\ficha{\cB}{12.88}{usuario}{Cliente}{teléfono o navegador web}
\pic at (\cB+0.95,12.88+0.52) {telefono};
\ficha{\cC}{12.88}{usuario}{Microemprendedor}{navegador (escritorio o móvil)}
\pic at (\cC+0.95,12.88+0.52) {navegador};
% 2. Canales
\ficha{\cA}{9.93}{navegador}{Chat web}{HTML + HTMX}
\ficha{\cB}{9.93}{avion}{Bot de Telegram}{clientes y avisos al dueño}
\ficha{\cC}{9.93}{api}{API de mensajes}{HTTP · JSON (bot y pruebas)}
\ficha{\cD}{9.93}{panel}{Panel sin código}{plantillas Jinja2 + HTMX}
% 3. Servicios (cinco fichas más angostas)
\newcommand{\fichac}[5]{%
  \node[ficha, minimum width=24mm] at (#1,#2) {};
  \pic at (#1,#2+0.52) {#3};
  \node[texto, text width=23mm] at (#1,#2+0.14) {{\bfseries #4}\\[1pt]{\tiny\color{black!60}#5}};
}
\fichac{1.5}{6.98}{burbuja}{Motor conversacional}{RAG y derivación}
\fichac{4.19}{6.98}{campana}{Avisos al dueño}{compras y consultas}
\fichac{6.89}{6.98}{etiqueta}{Catálogo e indexador}{productos y fotos}
\fichac{9.59}{6.98}{candado}{Cuentas y sesiones}{scrypt y CSRF}
\fichac{12.28}{6.98}{barras}{Registro de métricas}{tiempos, costo y huella}
% 4. Inteligencia artificial
\ficha{\cA}{4.03}{ojo}{Componente multimodal}{dos rutas y fusión RRF}
\ficha{\cB}{4.03}{red}{Representación de textos}{multilingual-E5 · 768 dim.}
\ficha{\cC}{4.03}{foto}{Representación de imágenes}{CLIP ViT-B/32 · 512 dim.}
\ficha{\cD}{4.03}{nube}{Proveedor de modelos}{API de Gemini u OpenAI}
% 5. Datos
\ficha{3.56}{1.08}{bd}{PostgreSQL + pgvector}{datos relacionales y vectores}
\ficha{6.92}{1.08}{carpeta}{Archivos de medios}{fotos del catálogo y de clientes}
\ficha{10.28}{1.08}{documento}{Configuración versionada}{YAML · prompts · SHA-256}

% Comunicación entre capas
\draw[enlace] (6.92,11.82) -- (6.92,11.33) node[midway, rotulo, xshift=1mm] {HTTPS · Telegram};
\draw[enlace] (6.92,8.87) -- (6.92,8.38) node[midway, rotulo, xshift=1mm] {HTTP (rutas de FastAPI)};
\draw[enlace] (6.92,5.92) -- (6.92,5.43) node[midway, rotulo, xshift=1mm] {interfaces de Python};
\draw[enlace] (6.92,2.97) -- (6.92,2.48) node[midway, rotulo, xshift=1mm] {SQLAlchemy · pgvector · archivos};
\end{tikzpicture}
\notafig{Cada ficha muestra un componente y, debajo de su nombre, la técnica o tecnología que lo implementa. El proveedor de modelos es el único componente externo: la generación de respuestas y el análisis de imágenes se realizan en la API del proveedor, mientras que los modelos de representación E5 (Wang et al., 2024) y CLIP (Radford et al., 2021) se ejecutan en el propio servidor. HTMX = biblioteca que actualiza fragmentos de una página web sin recargarla; CSRF = falsificación de peticiones en sitios cruzados; RRF = fusión por rango recíproco.}{Elaboración propia.}
\end{figure}

\begingroup
\setstretch{1.0}\footnotesize
\setlength{\tabcolsep}{4pt}
\begin{longtable}{>{\raggedright\arraybackslash}p{1.9cm}
                  >{\raggedright\arraybackslash}p{2.9cm}
                  >{\raggedright\arraybackslash}p{3.9cm}
                  >{\raggedright\arraybackslash}p{2.5cm}
                  >{\raggedright\arraybackslash}p{1.9cm}}
\caption{Capas de la arquitectura de la plataforma}
\label{tab:capas}\\
\hline
\textbf{Capa} & \textbf{Componentes} & \textbf{Responsabilidad} & \textbf{Tecnología} & \textbf{Detalle} \\
\hline
\endfirsthead
\caption[]{Capas de la arquitectura de la plataforma (continuación)}\\
\hline
\textbf{Capa} & \textbf{Componentes} & \textbf{Responsabilidad} & \textbf{Tecnología} & \textbf{Detalle} \\
\hline
\endhead
\hline
\endfoot
1. Usuarios & Cliente; microemprendedor & Originar las consultas de preventa, con texto o fotografías, y la configuración del negocio & Teléfono o navegador web & Sección \ref{sec:requisitos} \\
2. Canales y presentación & Chat web; bot de Telegram; API de mensajes; panel sin código & Recibir los mensajes y fotografías del cliente, entregarlos a los servicios y devolver la respuesta; ofrecer al dueño la configuración del agente sin escribir código & HTML, Jinja2 y HTMX; API de bots de Telegram; HTTP con JSON & Secciones \ref{subsec:panel} y~\ref{subsec:canales} \\
3. Servicios de la aplicación & Motor conversacional; avisos al dueño; catálogo e indexador; cuentas y sesiones; registro de métricas & Ejecutar la recuperación, el aumento del contexto y la generación de cada respuesta; derivar al dueño las ventas y las consultas que el agente no resuelve; mantener el catálogo y su índice; aislar la información de cada negocio; registrar tiempos, tokens y costo & FastAPI; scrypt y testigos CSRF & Secciones \ref{subsec:motor} y~\ref{sec:personalizacion} \\
4. Inteligencia artificial & Componente multimodal; representación de textos; representación de imágenes; proveedor de modelos & Interpretar la fotografía del cliente y fusionar sus rutas de búsqueda; convertir textos e imágenes en vectores; generar las respuestas y analizar las imágenes & multilingual-E5; CLIP ViT-B/32; API de Gemini u OpenAI & Secciones \ref{subsec:componentes} y~\ref{sec:multimodal} \\
5. Datos & Base de datos; archivos de medios; configuración versionada & Guardar el catálogo, los vectores, las conversaciones y las métricas; conservar las fotografías; fijar modelo, temperatura, instrucciones y parámetros & PostgreSQL con pgvector; archivos YAML con huella SHA-256 & Secciones \ref{subsec:datos} y~\ref{subsec:configuracion} \\
\end{longtable}
\endgroup
\vspace{-6pt}
\notatab{Cada capa usa solo los servicios de la capa inmediatamente inferior (Figura~\ref{fig:arquitectura}).}{Elaboración propia.}
```

Toda la información del catálogo pertenece a un negocio, y cada consulta a la base de datos se filtra por ese negocio, de modo que varios microemprendimientos comparten la plataforma sin acceder a la información de los demás (RC07). El panel verifica además, en cada petición, que el negocio solicitado sea el de la cuenta que inició la sesión.

### Pila tecnológica {#subsec:pila}

La Tabla~\ref{tab:stack} detalla las tecnologías que implementan cada capa, con la versión fijada en el PMV. La selección siguió tres criterios derivados de los requisitos: ejecutar los modelos de representación en el procesador de un servidor sin tarjeta gráfica, para contener el costo de operación (RC03); reunir los datos relacionales y los vectores en una sola base de datos, para no operar un servicio adicional; y fijar la versión de cada dependencia, para que las corridas de evaluación se repitan sobre el mismo software (RC06).

```latex
\begin{longtable}{>{\raggedright\arraybackslash}p{2.75cm}
                  >{\raggedright\arraybackslash}p{3.6cm}
                  >{\raggedright\arraybackslash}p{6.85cm}}
\caption{Pila tecnológica del PMV}
\label{tab:stack}\\
\hline
\textbf{Capa o función} & \textbf{Tecnología y versión} & \textbf{Uso en la plataforma} \\
\hline
\endfirsthead
\caption[]{Pila tecnológica del PMV (continuación)}\\
\hline
\textbf{Capa o función} & \textbf{Tecnología y versión} & \textbf{Uso en la plataforma} \\
\hline
\endhead
\hline
\endfoot
Lenguaje y dependencias & Python 3.12; uv con archivo de bloqueo & Lenguaje de toda la plataforma, elegido por su ecosistema de modelos de representación. El archivo de bloqueo fija la versión exacta de cada dependencia y permite reconstruir el mismo entorno. \\
Servidor web & FastAPI 0.142 sobre Starlette 1.7; uvicorn 0.54 & Rutas HTTP del panel, del chat web y de la API de mensajes; validación de formularios y archivos; ciclo de vida que precarga los modelos de representación antes de atender al primer cliente. \\
Presentación & Jinja2 3.1; htmx 2.0; hojas de estilo propias & Páginas generadas en el servidor. htmx reemplaza fragmentos de la página, como la lista de stock o los mensajes del chat, sin construir una aplicación de una sola página ni un paso de compilación del cliente. \\
Acceso a datos & SQLAlchemy 2.1; Alembic 1.20; psycopg 3.3 & Mapeo objeto-relacional del modelo de datos, migraciones versionadas del esquema y controlador de PostgreSQL. \\
Base de datos & PostgreSQL 16 con la extensión pgvector & Datos relacionales y vectores en una sola base, con el operador de distancia coseno de pgvector. \\
Modelos de representación & sentence-transformers 6.1; transformers 5.18; PyTorch 2.14 para CPU; Pillow 12.3 & Ejecución local de multilingual-E5 base (textos, 768 dimensiones) y CLIP ViT-B/32 (imágenes, 512 dimensiones). \\
Modelos de lenguaje & API de Gemini; API de OpenAI como alternativa; cliente HTTP httpx 0.28 & Generación de respuestas y análisis de imágenes con salida JSON conforme a un esquema. httpx es también el cliente del bot con la API de bots de Telegram. \\
Configuración & YAML; pydantic 2.13 & Parámetros versionados en archivos y validación de sus tipos y rangos al iniciar la aplicación. \\
Contenedores & Docker; Docker Compose & Imagen de la aplicación y orquestación de los servicios, sus volúmenes y su orden de arranque. \\
Calidad & pytest 9.1; Ruff 0.16; GitHub Actions & Pruebas automatizadas, verificación del estilo del código e integración continua sobre SQLite y PostgreSQL. \\
Entorno de desarrollo & Visual Studio Code; Git y GitHub & Edición y depuración del código en Python, control de versiones y revisión de cada incremento mediante solicitudes de cambios. \\
\end{longtable}
\notatab{Versiones del archivo de bloqueo del repositorio al cierre del sprint~4. Referencias: Python (Python Software Foundation, s.~f.), FastAPI (Ramírez, s.~f.), SQLAlchemy (Bayer, 2012), PostgreSQL (PostgreSQL Global Development Group, 2023), pgvector (Kane, 2021), sentence-transformers (Reimers y Gurevych, 2019), transformers (Wolf et al., 2020), PyTorch (Paszke et al., 2019) y Docker (Merkel, 2014).}{Elaboración propia.}
```

La biblioteca PyTorch se instala desde su repositorio de paquetes para procesador, sin las bibliotecas de cálculo en tarjetas gráficas, lo que reduce la imagen del contenedor en unos 4~GB. La presentación se resolvió con páginas generadas en el servidor y actualizaciones parciales con htmx, en lugar de una aplicación de una sola página, porque el panel y el chat se usan principalmente desde teléfonos móviles y así reciben páginas livianas que funcionan sin descargar ni ejecutar una aplicación completa en el navegador.

### Componentes e interfaces {#subsec:componentes}

Cada componente que puede reemplazarse se define como una interfaz de Python, es decir, un protocolo con las operaciones que otros componentes pueden invocar, y cuenta con una o más implementaciones. La Figura~\ref{fig:clases} muestra estas interfaces y sus implementaciones con la notación del diagrama de clases, y el Anexo~H reproduce su código. El motor conversacional depende solo de tres abstracciones: el proveedor del modelo de lenguaje, el recuperador y el componente multimodal; a su vez, el recuperador depende de un codificador de textos y el componente multimodal, de un analizador y un codificador de imágenes.

```latex
\begin{figure}[!htbp]
\centering
\caption{Diagrama de clases de las interfaces y sus implementaciones}
\label{fig:clases}
\begin{tikzpicture}[
  font=\sffamily\tiny,
  clase/.style={rectangle split, rectangle split parts=2, draw=black!55, rounded corners=1.5pt,
                align=left, inner sep=2pt, line width=0.5pt, text=tinta,
                rectangle split part fill={#1, white}},
  clase/.default=capaaplicacion,
  impl/.style={draw=black!45, fill=white, rounded corners=1.5pt, align=center, inner sep=2pt,
               text=tinta, line width=0.5pt, minimum height=7mm},
  realiza/.style={dashed, line width=0.5pt, tinta!75},
  triangulo/.style={-{Triangle[open, length=2.2mm, width=2.4mm]}, dashed, line width=0.5pt, tinta!75},
  asocia/.style={-{Stealth[length=1.6mm]}, line width=0.6pt, tinta!80},
  usa/.style={-{Stealth[length=1.6mm, open]}, dashed, line width=0.5pt, tinta!75},
  rotulo/.style={font=\sffamily\tiny, text=black!60, inner sep=1pt}
]
% Sin guiones de partición dentro de los nombres de clases y métodos
\hyphenpenalty=10000 \exhyphenpenalty=10000 \lefthyphenmin=64
\newcommand{\cabecera}[2]{\makebox[\linewidth][c]{\color{black!60}#1}\\\makebox[\linewidth][c]{\textbf{\scriptsize #2}}}
\newcommand{\interfaz}[1]{\cabecera{«interfaz»}{#1}}
\newcommand{\sangria}{\hspace*{2.5mm}}
\def\xA{2.3} \def\xB{6.95} \def\xC{11.55}

% Fila 1: raíz de composición, motor y canales
\node[clase=capausuarios, text width=32mm] (fabrica) at (\xA,0.2)
  {\cabecera{función}{crear\_app()}\nodepart{two}crea las implementaciones según la configuración y las inyecta (raíz de composición)};
\node[clase, text width=40mm] (motor) at (\xB,0)
  {\cabecera{clase}{MotorConversacional}\nodepart{two}
   + responder(negocio\_id, texto, canal,\\ \sangria conversacion\_id, imagen) : Resultado\\
   + conversacion\_externa(negocio\_id,\\ \sangria canal, ref\_externa, nueva) : str};
\node[clase=capacanales, text width=32mm] (canales) at (\xC,0.2)
  {\cabecera{rutas FastAPI}{Canales}\nodepart{two}chat web (/chat), API de mensajes (/api) y panel (/panel)};

% Fila 2: las tres dependencias del motor
\node[clase=capaia, text width=38mm, anchor=north] (proveedor) at (\xA,-1.6)
  {\interfaz{ProveedorLLM}\nodepart{two}
   + generar(sistema, turnos, modelo,\\ \sangria temperatura, max\_tokens)\\ \sangria : RespuestaLLM\\
   + generar\_json\_con\_imagen(\\ \sangria instrucciones, imagen, tipo\_mime,\\ \sangria esquema, \ldots) : RespuestaLLM};
\node[clase=capaia, text width=38mm, anchor=north] (recuperador) at (\xB,-1.6)
  {\interfaz{Recuperador}\nodepart{two}
   + recuperar(sesion, negocio\_id,\\ \sangria consulta, tipo, top\_k, umbral)\\ \sangria : list[Recuperado]\\
   + recuperar\_por\_imagen(sesion,\\ \sangria negocio\_id, vector, modelo, top\_k,\\ \sangria umbral) : list[Recuperado]};
\node[clase, text width=38mm, anchor=north] (vision) at (\xC,-1.6)
  {\cabecera{clase}{ComponenteVision}\nodepart{two}
   estrategia: clip | descripcion | fusion\\
   + analizar(imagen, tipo\_mime)\\ \sangria : AnalisisFoto};

% Columna A: implementaciones del proveedor e indexador
\coordinate (nudoP) at ($(proveedor.south)+(0,-0.42)$);
\node[impl, text width=11mm, anchor=north] (gemini) at ($(proveedor.south)+(-1.45,-0.85)$) {Proveedor\\Gemini};
\node[impl, text width=11mm, anchor=north] (openai) at ($(proveedor.south)+(0,-0.85)$) {Proveedor\\OpenAI};
\node[impl, text width=11mm, anchor=north] (pfalso) at ($(proveedor.south)+(1.45,-0.85)$) {Proveedor\\Falso};
\node[clase, text width=38mm, anchor=north] (indexador) at ($(openai.south)+(0,-0.7)$)
  {\cabecera{clase}{Indexador}\nodepart{two}
   + indexar\_producto(sesion, producto)\\
   + indexar\_imagen(sesion, imagen,\\ \sangria contenido)\\
   + reindexar\_negocio(sesion,\\ \sangria negocio\_id)};

% Columna B: recuperador vectorial y codificador de texto
\node[impl, text width=36mm, anchor=north] (vectorial) at ($(recuperador.south)+(0,-0.75)$)
  {\textbf{RecuperadorVectorial}\\ búsqueda exacta por coseno en pgvector};
\node[clase=capaia, text width=38mm, anchor=north] (codtexto) at ($(vectorial.south)+(0,-0.65)$)
  {\interfaz{CodificadorTexto}\nodepart{two}
   + codificar\_consultas(textos)\\ \sangria : list[vector]\\
   + codificar\_pasajes(textos)\\ \sangria : list[vector]};
\coordinate (nudoT) at ($(codtexto.south)+(0,-0.42)$);
\node[impl, text width=15mm, anchor=north] (e5) at ($(codtexto.south)+(-1.0,-0.85)$) {CodificadorE5\\ (768 dim.)};
\node[impl, text width=15mm, anchor=north] (tfalso) at ($(codtexto.south)+(1.0,-0.85)$) {Codificador\\Falso};

% Columna C: análisis e imagen
\node[clase=capaia, text width=38mm, anchor=north] (analizador) at ($(vision.south)+(0,-0.65)$)
  {\interfaz{AnalizadorImagen}\nodepart{two}
   + describir(imagen, tipo\_mime)\\ \sangria : DescripcionImagen\\
   + proponer\_producto(imagen,\\ \sangria tipo\_mime) : PropuestaProducto};
\node[impl, text width=36mm, anchor=north] (analizadorllm) at ($(analizador.south)+(0,-0.75)$)
  {\textbf{AnalizadorLLM}\\ usa ProveedorLLM y valida el JSON};
\node[clase=capaia, text width=38mm, anchor=north] (codimagen) at ($(analizadorllm.south)+(0,-0.65)$)
  {\interfaz{CodificadorImagen}\nodepart{two}
   + codificar(imagenes) : list[vector]};
\coordinate (nudoI) at ($(codimagen.south)+(0,-0.42)$);
\node[impl, text width=15mm, anchor=north] (clip) at ($(codimagen.south)+(-1.0,-0.85)$) {CodificadorClip\\ (512 dim.)};
\node[impl, text width=15mm, anchor=north] (ifalso) at ($(codimagen.south)+(1.0,-0.85)$) {Codificador\\ImagenFalso};

% Relaciones de la fila 1
\draw[usa] (fabrica) -- node[rotulo, above=1.5pt] {crea} (motor);
\draw[asocia] (canales) -- node[rotulo, above=1.5pt] {invoca} (motor);
\draw[asocia] ([xshift=-12mm]motor.south) -- ++(0,-0.42) -| (proveedor.north);
\draw[asocia] (motor.south) -- (recuperador.north);
\draw[asocia] ([xshift=12mm]motor.south) -- ++(0,-0.42) -| (vision.north);
% Realizaciones (línea discontinua con triángulo hacia la interfaz)
\foreach \n in {gemini, openai, pfalso} \draw[realiza] (\n.north) |- (nudoP);
\draw[triangulo] (nudoP) -- (proveedor.south);
\draw[triangulo] (vectorial.north) -- (recuperador.south);
\foreach \n in {e5, tfalso} \draw[realiza] (\n.north) |- (nudoT);
\draw[triangulo] (nudoT) -- (codtexto.south);
\draw[triangulo] (analizadorllm.north) -- (analizador.south);
\foreach \n in {clip, ifalso} \draw[realiza] (\n.north) |- (nudoI);
\draw[triangulo] (nudoI) -- (codimagen.south);
% Dependencias de uso
\draw[usa] (vectorial.south) -- (codtexto.north);
\draw[usa] (vision.south) -- (analizador.north);
\draw[usa] (vision.east) -- ++(0.22,0) |- (codimagen.east);
\draw[usa] (indexador.east) -- ++(0.3,0) |- (codtexto.west);
\coordinate (carril) at (9.25,0);
\coordinate (fondo) at ($(e5.south)+(0,-0.35)$);
\draw[usa] (indexador.south) -- (indexador.south |- fondo) -- (carril |- fondo) |- (codimagen.west);
\end{tikzpicture}
\notafig{Notación del diagrama de clases: la línea discontinua con triángulo indica que la clase implementa la interfaz; la flecha discontinua, que la usa; y la flecha continua, que la invoca. Los nombres corresponden a las clases del código fuente. Las implementaciones ``falsas'' responden de forma determinista, sin red ni modelos, y son las que usan las pruebas automatizadas. El canal de avisos al dueño (interfaz \textit{Notificador}, sección~\ref{subsec:derivacion}) sigue el mismo patrón y se omite para no recargar la figura.}{Elaboración propia.}
\end{figure}
```

Las implementaciones se eligen en un único punto, la función que crea la aplicación, según los archivos de configuración: el proveedor de modelos se instancia a partir del nombre configurado, y los codificadores, a partir del nombre del modelo de representación. Esta función, que actúa como raíz de composición, entrega cada implementación a los componentes que la usan, de modo que ningún componente crea sus propias dependencias. Así, cambiar de Gemini a un modelo de OpenAI requiere modificar el proveedor y el modelo en la configuración, y sustituir el modelo de representación de textos requiere, además, reconstruir el índice vectorial. Las mismas interfaces permiten que las pruebas automatizadas reemplacen el proveedor y los codificadores por implementaciones falsas, sin consumir la API del proveedor ni descargar los modelos.

### Modelo de datos {#subsec:datos}

La Figura~\ref{fig:datos} presenta el modelo de datos de la plataforma, organizado en cuatro grupos: las cuentas de acceso, el catálogo del negocio, el índice vectorial y las conversaciones con sus avisos al dueño y su registro de métricas. El negocio es la entidad raíz: cada tabla del catálogo, del índice y de las conversaciones lo referencia, directa o indirectamente, lo que permite filtrar cualquier consulta por negocio.

Tres decisiones del modelo responden directamente a los requisitos. Primero, el stock se registra en la variante y no en el producto, porque el cliente pregunta por una talla y un color concretos (RF02). Segundo, la tabla *fragmento\_indexado* guarda, para cada producto, política o fotografía, el texto que se representó, el nombre del modelo que lo representó y el vector resultante; la columna del modelo permite que coexistan en la base las representaciones de dos modelos, por ejemplo durante una comparación, y cada búsqueda filtra por el modelo vigente. Tercero, la tabla *registro\_respuesta* guarda una fila por cada respuesta del agente, con los tiempos de cada etapa, los tokens, el costo, el modelo y su versión, la estrategia de visión, los productos recuperados con su puntaje y la huella de la configuración, que son los datos de los que se calculan los indicadores D1.3, D1.5 y D3 (RF08).

El esquema se crea y se modifica mediante migraciones versionadas: el PMV acumula siete, una por cada ampliación del modelo (esquema inicial, catálogo e índice, visión, cuentas, conversaciones de canales externos, derivación al dueño y fotos en las respuestas). La aplicación aplica las migraciones pendientes al arrancar, y la integración continua comprueba que el esquema que generan coincide con el que declara el código. El tipo de la columna del vector se adapta a la base de datos: en PostgreSQL usa el tipo *vector* de pgvector y, en las pruebas locales sobre SQLite, se almacena como JSON.

```latex
\newgeometry{left=1.5cm,right=1.5cm,top=2.5cm,bottom=2.5cm,footskip=0.8cm}
\begin{landscape}
\begin{figure}[H]
\centering
\caption{Modelo entidad-relación de la plataforma}
\label{fig:datos}
\begin{tikzpicture}[
  scale=1.41, transform shape,
  font=\sffamily\tiny,
  tabla/.style={rectangle split, rectangle split parts=2, draw=black!50, rounded corners=2pt,
                text width=29mm, align=left, inner sep=2pt, execute at begin node={\hyphenpenalty=10000\exhyphenpenalty=10000}, line width=0.5pt, anchor=north,
                rectangle split part fill={#1, white}},
  rel/.style={line width=0.6pt, tinta!75},
  card/.style={font=\sffamily\tiny\bfseries, text=tinta, inner sep=1pt}
]
\newcommand{\entidad}[6]{% id, nombre, x, y, color, atributos
  \node[tabla=#5] (#1) at (#3,#4) {\textbf{\scriptsize #2}\nodepart{two}#6};
}
\def\pk{\textbf{PK}~} \def\fk{\textit{FK}~}
% Columna 1: cuentas e índice
\entidad{usuario}{usuario}{1.65}{0}{capaaplicacion}{\pk id\\ \fk negocio\_id (único)\\ usuario (único)\\ clave\_hash (scrypt)\\ creado\_en}
\entidad{sesion}{sesion\_panel}{1.65}{-2.75}{capaaplicacion}{\pk token\_hash (SHA-256)\\ \fk usuario\_id\\ csrf\\ creada\_en, expira\_en}
\entidad{fragmento}{fragmento\_indexado}{1.65}{-5.5}{capaia}{\pk id\\ \fk negocio\_id\\ tipo (producto, política o imagen)\\ ref\_id\\ modelo\\ texto\\ vector (pgvector)\\ actualizado\_en}
% Columna 2: negocio y políticas
\entidad{negocio}{negocio}{5.2}{0}{capausuarios}{\pk id\\ slug (único)\\ nombre\\ tono\\ whatsapp\\ telegram\_dueno\\ vinculo\_hash, vinculo\_expira\\ creado\_en}
\entidad{politica}{politica}{5.2}{-3.35}{capadatos}{\pk id\\ \fk negocio\_id\\ tipo (envío, horario, pago, cambios u otro)\\ texto}
% Columna 3: catálogo
\entidad{producto}{producto}{8.75}{0}{capadatos}{\pk id\\ \fk negocio\_id\\ nombre, categoria\\ descripcion\\ precio\\ atributos (JSON)\\ actualizado\_en}
\entidad{variante}{variante}{8.75}{-3.05}{capadatos}{\pk id\\ \fk producto\_id\\ talla, color\\ stock\\ precio (opcional)}
\entidad{imagen}{imagen\_producto}{8.75}{-5.5}{capadatos}{\pk id\\ \fk producto\_id\\ ruta\\ tipo\_mime\\ creado\_en}
% Columna 4: conversaciones y métricas
\entidad{conversacion}{conversacion}{12.3}{0}{capacanales}{\pk id (UUID)\\ \fk negocio\_id\\ canal\\ ref\_externa (HMAC)\\ creada\_en}
\entidad{aviso}{aviso}{15.9}{0}{capacanales}{\pk id\\ \fk negocio\_id\\ \fk conversacion\_id\\ motivo (compra o consulta)\\ resumen, codigo\\ canal, estado\\ creado\_en, actualizado\_en\\ enviado\_en, detalle\_envio}
\entidad{mensaje}{mensaje}{12.3}{-2.4}{capacanales}{\pk id\\ \fk conversacion\_id\\ rol (cliente o agente)\\ texto\\ tiene\_imagen, imagen\_ruta\\ productos\_mostrados\\ creado\_en}
\node[tabla=capacanales, text width=62mm] (registro) at (13.85,-5.35) {\textbf{\scriptsize registro\_respuesta}\nodepart{two}\setstretch{1.0}\renewcommand{\arraystretch}{1.0}\begin{tabular}{@{}>{\raggedright\arraybackslash}p{27mm}>{\raggedright\arraybackslash}p{30mm}@{}}\pk id & tokens\_salida\_vision\\ \fk conversacion\_id & costo\_usd, costo\_pen\\ \fk negocio\_id & pen\_por\_usd\\ \fk mensaje\_cliente\_id & proveedor, modelo\\ \fk mensaje\_agente\_id & version\_modelo\\ canal, creado\_en & version\_reportada\\ t\_total\_ms, t\_imagen\_ms & temperatura\\ t\_recuperacion\_ms & vision\_habilitada\\ t\_generacion\_ms & tiene\_imagen, vision\_detalle\\ tokens\_entrada & estrategia\_vision\\ tokens\_salida & modelo\_embeddings\\ tokens\_razonamiento & fragmentos\_recuperados\\ tokens\_entrada\_vision & huella\_config, resultado\\ derivacion & detalle\_error\end{tabular}};

% Relaciones (1 a N salvo indicación)
\draw[rel] (negocio.west) -- node[card, above, pos=0.15] {1} node[card, above, pos=0.85] {1} (usuario.east |- negocio.west);
\draw[rel] (usuario.south) -- node[card, right, pos=0.2] {1} node[card, right, pos=0.8] {N} (sesion.north);
\draw[rel] (negocio.south) -- node[card, right, pos=0.2] {1} node[card, right, pos=0.8] {N} (politica.north);
\draw[rel] ($(negocio.west)+(0,-0.5)$) -- ++(-0.25,0) |- node[card, above, pos=0.8] {N} ([yshift=-4mm]fragmento.east |- fragmento.north);
\node[card, above left] at ($(negocio.west)+(0,-0.5)$) {1};
\draw[rel] (negocio.east) -- node[card, above, pos=0.15] {1} node[card, above, pos=0.85] {N} (producto.west |- negocio.east);
\draw[rel] (producto.south) -- node[card, right, pos=0.2] {1} node[card, right, pos=0.8] {N} (variante.north);
\draw[rel] ($(producto.east)+(0,-0.5)$) -- ++(0.25,0) |- node[card, above, pos=0.8] {N} ([yshift=-4mm]imagen.east |- imagen.north);
\node[card, above right] at ($(producto.east)+(0,-0.5)$) {1};
\draw[rel] (negocio.north) -- ++(0,0.35) -| node[card, above, pos=0.05] {1} node[card, right, pos=0.95] {N} (conversacion.north);
\draw[rel] (conversacion.south) -- node[card, right, pos=0.2] {1} node[card, right, pos=0.8] {N} (mensaje.north);
\draw[rel] ([yshift=-3mm]conversacion.north east) -- node[card, above, pos=0.15] {1} node[card, above, pos=0.85] {N} ([yshift=-3mm]aviso.north west |- conversacion.north east);
\draw[rel] (mensaje.south) -- node[card, right, pos=0.25] {1} node[card, right, pos=0.75] {1} (mensaje.south |- registro.north);
\end{tikzpicture}
\notafig{PK = clave primaria; FK = clave foránea. Los números en los extremos de cada relación indican su cardinalidad. Los colores agrupan las tablas por función: cuentas (lila), catálogo (verde), índice vectorial (ámbar) y conversaciones, avisos y métricas (azul). La Tabla~\ref{tab:diccionario} describe cada columna.}{Elaboración propia.}
\end{figure}
\end{landscape}
\restoregeometry
```

La Tabla~\ref{tab:diccionario} es el diccionario de datos: describe los campos de las doce tablas de la Figura~\ref{fig:datos}, tal como están declarados en el código del PMV. Los tipos corresponden a PostgreSQL; el tipo *vector* es el de la extensión pgvector.

```latex
\begingroup
\setstretch{1.0}\footnotesize
\setlength{\tabcolsep}{4pt}
\begin{longtable}{>{\raggedright\arraybackslash}p{3.9cm}
                  >{\raggedright\arraybackslash}p{2.4cm}
                  >{\raggedright\arraybackslash}p{2.2cm}
                  >{\raggedright\arraybackslash}p{4.5cm}}
\caption{Diccionario de datos de la plataforma}
\label{tab:diccionario}\\
\hline
\textbf{Campo} & \textbf{Tipo} & \textbf{Restricción} & \textbf{Descripción} \\
\hline
\endfirsthead
\caption[]{Diccionario de datos de la plataforma (continuación)}\\
\hline
\textbf{Campo} & \textbf{Tipo} & \textbf{Restricción} & \textbf{Descripción} \\
\hline
\endhead
\hline
\endfoot
\hline
\multicolumn{4}{@{}p{14.1cm}@{}}{\rule{0pt}{14pt}\setstretch{1.0}\small\textit{Nota.} PK = clave primaria; FK = clave foránea; obligatorio = no admite nulos; nulo = admite nulos; opcional = admite texto vacío. Elaboración propia, a partir del modelo de datos del PMV.} \\
\endlastfoot
\multicolumn{4}{l}{\textbf{negocio}: microemprendimiento registrado en la plataforma} \\
id & entero & PK & Identificador del negocio \\
slug & texto (60) & único & Identificador corto usado en las direcciones del chat y del panel \\
nombre & texto (120) & obligatorio & Nombre comercial \\
tono & texto & opcional & Tono de comunicación configurado por el dueño \\
whatsapp & texto (15) & nulo & WhatsApp del negocio para concretar las ventas, con código de país \\
telegram\_dueno & texto (32) & nulo & Chat de Telegram en el que el dueño recibe los avisos \\
vinculo\_hash & texto (64) & nulo & Resumen SHA-256 del código de un solo uso que vincula el Telegram del dueño \\
vinculo\_expira & fecha y hora & nulo & Vencimiento del código de vínculo (30 minutos) \\
creado\_en & fecha y hora & obligatorio & Fecha de registro \\
\hline
\multicolumn{4}{l}{\textbf{usuario}: cuenta del dueño en el panel (una por negocio)} \\
id & entero & PK & Identificador de la cuenta \\
negocio\_id & entero & FK, único & Negocio de la cuenta \\
usuario & texto (60) & único & Correo o nombre de usuario, en minúsculas \\
clave\_hash & texto (255) & obligatorio & Derivación scrypt de la contraseña con su sal; nunca la contraseña \\
creado\_en & fecha y hora & obligatorio & Fecha de creación \\
\hline
\multicolumn{4}{l}{\textbf{sesion\_panel}: sesión abierta en el panel} \\
token\_hash & texto (64) & PK & Resumen SHA-256 del testigo de la cookie \\
usuario\_id & entero & FK & Cuenta de la sesión \\
csrf & texto (64) & obligatorio & Testigo contra la falsificación de peticiones \\
creada\_en & fecha y hora & obligatorio & Inicio de la sesión \\
expira\_en & fecha y hora & obligatorio & Vencimiento (siete días después del inicio) \\
\hline
\multicolumn{4}{l}{\textbf{producto}: producto del catálogo} \\
id & entero & PK & Identificador del producto \\
negocio\_id & entero & FK & Negocio al que pertenece \\
nombre & texto (160) & obligatorio & Nombre del producto \\
descripcion & texto & opcional & Descripción libre \\
categoria & texto (80) & opcional & Categoría \\
precio & decimal (10, 2) & obligatorio & Precio base en soles \\
atributos & JSON & opcional & Características en pares nombre: valor \\
actualizado\_en & fecha y hora & obligatorio & Última modificación \\
\hline
\multicolumn{4}{l}{\textbf{variante}: combinación de talla y color de un producto} \\
id & entero & PK & Identificador de la variante \\
producto\_id & entero & FK & Producto al que pertenece \\
talla & texto (20) & opcional & Talla \\
color & texto (40) & opcional & Color \\
stock & entero & obligatorio & Unidades disponibles \\
precio & decimal (10, 2) & nulo & Precio propio; si es nulo, se usa el del producto \\
\hline
\multicolumn{4}{l}{\textbf{imagen\_producto}: fotografía de un producto} \\
id & entero & PK & Identificador de la foto \\
producto\_id & entero & FK & Producto al que pertenece \\
ruta & texto (255) & obligatorio & Ruta del archivo en la carpeta de medios \\
tipo\_mime & texto (40) & obligatorio & Formato de la imagen (JPG, PNG o WEBP) \\
creado\_en & fecha y hora & obligatorio & Fecha de carga \\
\hline
\multicolumn{4}{l}{\textbf{politica}: política del negocio (una por tipo)} \\
id & entero & PK & Identificador de la política \\
negocio\_id & entero & FK; único con tipo & Negocio al que pertenece \\
tipo & texto (30) & obligatorio & Envío, horario, pago, cambios u otro \\
texto & texto & obligatorio & Contenido de la política \\
\hline
\multicolumn{4}{l}{\textbf{fragmento\_indexado}: texto o foto representado en el índice vectorial} \\
id & entero & PK & Identificador del fragmento \\
negocio\_id & entero & FK & Negocio al que pertenece \\
tipo & texto (20) & único con ref\_id y modelo & Producto, política o imagen \\
ref\_id & entero & obligatorio & Identificador del producto, la política o la foto \\
modelo & texto (120) & obligatorio & Modelo de representación que generó el vector \\
texto & texto & obligatorio & Texto representado (sin precio ni stock) \\
vector & vector & obligatorio & Representación normalizada (768 dimensiones con E5; 512 con CLIP) \\
actualizado\_en & fecha y hora & obligatorio & Última actualización \\
\hline
\multicolumn{4}{l}{\textbf{conversacion}: conversación de un cliente por un canal} \\
id & texto (36) & PK & Identificador UUID \\
negocio\_id & entero & FK, nulo & Negocio que atiende \\
canal & texto (20) & obligatorio & Web, API, Telegram, evaluación o carga \\
ref\_externa & texto (64) & nulo & Seudónimo HMAC del chat en un canal externo \\
creada\_en & fecha y hora & obligatorio & Inicio de la conversación \\
\hline
\multicolumn{4}{l}{\textbf{mensaje}: mensaje de una conversación} \\
id & entero & PK & Identificador del mensaje \\
conversacion\_id & texto (36) & FK & Conversación a la que pertenece \\
rol & texto (10) & obligatorio & Cliente o agente \\
texto & texto & obligatorio & Contenido del mensaje \\
tiene\_imagen & lógico & obligatorio & Si el cliente adjuntó una foto \\
imagen\_ruta & texto (255) & nulo & Ruta de la foto del cliente, si se conserva \\
productos\_mostrados & JSON & nulo & Productos cuyas fotos acompañaron la respuesta del agente \\
creado\_en & fecha y hora & obligatorio & Fecha del mensaje \\
\hline
\multicolumn{4}{l}{\textbf{aviso}: conversación derivada al dueño (a lo más una pendiente por conversación)} \\
id & entero & PK & Identificador del aviso \\
negocio\_id & entero & FK & Negocio que recibe el aviso \\
conversacion\_id & texto (36) & FK & Conversación derivada \\
motivo & texto (20) & obligatorio & Compra o consulta \\
resumen & texto & obligatorio & Producto, talla, color y cantidad, o lo que el cliente necesita, según el modelo \\
codigo & texto (8) & obligatorio & Código corto que el cliente menciona al escribir al negocio \\
canal & texto (20) & obligatorio & Canal de la conversación \\
estado & texto (12) & obligatorio & Pendiente o atendido \\
creado\_en,\newline actualizado\_en & fecha y hora & obligatorio & Creación y última actualización \\
enviado\_en & fecha y hora & nulo & Envío al Telegram del dueño \\
detalle\_envio & texto (200) & nulo & Motivo por el que no se envió, si es el caso \\
\hline
\multicolumn{4}{l}{\textbf{registro\_respuesta}: métricas de cada respuesta del agente} \\
id & entero & PK & Identificador del registro \\
conversacion\_id & texto (36) & FK & Conversación \\
negocio\_id & entero & FK, nulo & Negocio \\
mensaje\_cliente\_id & entero & FK & Mensaje que se respondió \\
mensaje\_agente\_id & entero & FK, nulo & Respuesta; nula si la respuesta falló \\
canal & texto (20) & obligatorio & Canal de la conversación \\
creado\_en & fecha y hora & obligatorio & Fecha de la respuesta \\
t\_total\_ms & real & obligatorio & Tiempo desde la recepción hasta el envío, en ms (D1.3) \\
t\_imagen\_ms,\newline t\_recuperacion\_ms,\newline t\_generacion\_ms & real & nulo & Tiempo de cada etapa, en ms \\
tokens\_entrada,\newline tokens\_salida & entero & obligatorio & Tokens de todas las llamadas al modelo \\
tokens\_razonamiento & entero & obligatorio & Parte de la salida que corresponde a razonamiento \\
tokens\_entrada\_vision,\newline tokens\_salida\_vision & entero & obligatorio & Parte de los tokens que corresponde al análisis de la imagen \\
costo\_usd,\newline costo\_pen & real & obligatorio & Costo estimado en dólares y soles (D1.5) \\
pen\_por\_usd & real & obligatorio & Tipo de cambio aplicado \\
proveedor,\newline modelo & texto (30),\newline texto (80) & obligatorio & Proveedor y modelo configurados \\
version\_modelo,\newline version\_reportada & texto (80) & reportada nula & Versión configurada y versión que informó la API \\
temperatura & real & obligatorio & Temperatura de la generación \\
vision\_habilitada & lógico & obligatorio & Estado del interruptor de visión \\
tiene\_imagen & lógico & obligatorio & Si la consulta tuvo foto (D3.2) \\
estrategia\_vision & texto (20) & nulo & Clip, descripción o fusión \\
vision\_detalle & JSON & nulo & Descripción de la foto, productos de cada ruta y errores \\
\pagebreak % Las últimas filas pasan junto con la nota (el pie final es más alto que el de continuación).
modelo\_embeddings & texto (120) & nulo & Modelo de representación de textos usado \\
fragmentos\_recuperados & JSON & nulo & Productos y políticas entregados al modelo, con su puntaje \\
huella\_config & texto (64) & obligatorio & Huella SHA-256 de la configuración \\
derivacion & texto (20) & nulo & Motivo de la derivación al dueño (compra o consulta), si la hubo \\
resultado & texto (10) & obligatorio & Ok o error \\
detalle\_error & texto & nulo & Descripción de la falla, si la hubo \\
\end{longtable}
\endgroup

```
### Configuración versionada y trazabilidad {#subsec:configuracion}

La configuración que afecta a las respuestas no se escribe en el código, sino en cinco archivos YAML versionados en el repositorio, más las plantillas de instrucciones del agente y del análisis de imágenes: los modelos de generación (proveedor, identificador, versión, temperatura, máximo de tokens de salida y tiempo de espera), los precios por millón de tokens con su fuente y fecha, los parámetros de recuperación, los de visión y los del agente. Al iniciar, la aplicación valida los tipos y rangos de cada parámetro y se detiene si el modelo configurado no tiene un precio registrado, porque sin él no podría calcular el indicador D1.5.

Para comprobar qué configuración produjo cada respuesta, la aplicación calcula una huella del contenido de esos archivos, según la Ecuación~\ref{eq:huella}:

```latex
\begin{equation}
h = \mathrm{SHA256}\Big(\big\Vert_{f \in F} \; \mathit{ruta}(f) \,\Vert\, \texttt{0x00} \,\Vert\, \mathit{contenido}(f) \,\Vert\, \texttt{0x00}\Big),
\label{eq:huella}
\end{equation}

\noindent donde $F$ es la lista ordenada de archivos de configuración y de plantillas de instrucciones, y $\Vert$ denota la concatenación de bytes. La huella se registra en cada fila de métricas, de modo que dos corridas de evaluación son comparables solo si comparten la misma huella. Esta trazabilidad es necesaria porque fijar la temperatura en cero reduce, pero no elimina, la variación de las respuestas de un modelo de lenguaje (Ouyang et al., 2025), y cualquier cambio en las instrucciones o en los parámetros debe quedar a la vista (RC06). La Tabla~\ref{tab:parametros} resume los parámetros con los que se configuró el PMV.

\begingroup
\setstretch{1.0}\small
\setlength{\tabcolsep}{4pt}
\renewcommand{\arraystretch}{1.15}
\begin{longtable}{>{\raggedright\arraybackslash}p{3.8cm} >{\raggedright\arraybackslash}p{3.9cm} >{\raggedright\arraybackslash}p{5.8cm}}
\caption{Parámetros versionados del motor conversacional y del componente multimodal}
\label{tab:parametros}\\
\hline
\textbf{Parámetro} & \textbf{Valor en el PMV} & \textbf{Fuente o justificación} \\
\hline
\endfirsthead
\caption[]{Parámetros versionados del motor conversacional y del componente multimodal (continuación)}\\
\hline
\textbf{Parámetro} & \textbf{Valor en el PMV} & \textbf{Fuente o justificación} \\
\hline
\endhead
\hline
\endfoot
Modelo de generación y de análisis de imágenes & Gemini, con identificador y versión fijos; alternativa: GPT-6 Luna & Modelos multimodales vigentes de los dos proveedores (Gemini Team, 2023; OpenAI, 2026); la elección se hace con el subconjunto de desarrollo \\
Temperatura & 0 & Reduce la variación de las respuestas entre ejecuciones (Ouyang et al., 2025) \\
Máximo de tokens de salida & 1024 & Una respuesta de chat de preventa ocupa una fracción de ese límite; el tope acota el costo de una respuesta \\
Tiempo máximo de espera de la API & 30~s & Triplica el límite de 10~s de D1.3 (Nielsen, 1993): una respuesta más lenta se registra como error y no deja la conversación en espera \\
Historial entregado al modelo & 10 turnos & Cubre una conversación de preventa completa sin que el contexto, y con él el costo, crezca sin límite \\
Mensajes del cliente en la consulta de recuperación & 2 (el actual y el anterior) & Permite recuperar el producto en preguntas que dependen del mensaje anterior, como «¿y en negro?» \\
Modelo de representación de textos & multilingual-E5 base, 768 dimensiones & Admite consultas en español (Wang et al., 2024) \\
Productos entregados al modelo (\textit{top-k}) & 5 & Incluye el producto consultado y alternativas cercanas sin alargar el contexto; se ajusta con el subconjunto de desarrollo \\
Umbral de similitud & 0 (no descarta productos) & El modelo decide con las fichas recuperadas; un umbral fijo descartaría productos válidos cuando la consulta es breve \\
Políticas del negocio & Siempre incluidas en el contexto & Las consultas de envío, pago u horario no nombran un producto y no se recuperarían por similitud \\
Modelo de representación de imágenes & CLIP ViT-B/32, 512 dimensiones & Representa imágenes y textos en un mismo espacio (Radford et al., 2021) \\
Estrategia de recuperación por imagen & Fusión con RRF, constante $k = 60$ & Valor de $k$ propuesto por Cormack et al. (2009) \\
Candidatos por ruta antes de la fusión & 10 & El doble del \textit{top-k}, para que la fusión ordene más candidatos de los que entrega \\
Resolución del análisis de imágenes & Media (529 tokens por imagen) & Equilibrio entre detalle y costo, medido con Gemini 3.5 Flash-Lite; se elige con el subconjunto de desarrollo \\
Componente multimodal & Activado o desactivado por configuración & Necesario para medir la ganancia multimodal D3.3 con las mismas consultas (sección~\ref{sec:metodologia}) \\
Instrucciones del sistema & Quinta versión, con las reglas de derivación al dueño y las marcas de fotos y de catálogo & Cada versión se conserva en el repositorio y cambia la huella de la configuración (RC06) \\
Derivación al dueño & Activada; sin envío de avisos en la evaluación y en la prueba de carga & Las corridas de medición no deben notificar al dueño; los avisos se registran igual para revisarlos \\
Fotos en las respuestas & Activadas, hasta tres por respuesta & Las mismas que el agente nombra, en el límite habitual de una recomendación; más fotos alargarían el chat \\
\end{longtable}
\endgroup
\vspace{-6pt}
\notatab{RRF = fusión por rango recíproco. Los tokens por imagen se midieron con Gemini 3.5 Flash-Lite: 256, 529 y 1089 en resolución baja, media y alta. GPT-6 Luna es un modelo de razonamiento: se configura con el razonamiento desactivado, condición para que su API acepte la temperatura cero (OpenAI, 2026), y como no publica versiones con fecha, se registra la versión que informa la API en cada respuesta. El modelo, la estrategia de visión y la resolución se eligen con el subconjunto de desarrollo del corpus, según la sección~\ref{sec:metodologia}; los valores de la tabla son los de la configuración inicial.}{Elaboración propia.}

```
### Diseño del motor conversacional basado en RAG {#subsec:motor}

El motor conversacional atiende cada mensaje del cliente mediante la secuencia de recuperación, aumento del contexto y generación que caracteriza a los sistemas RAG (Gao et al., 2023; Lewis et al., 2020). La Figura~\ref{fig:secuencia} muestra, con un diagrama de secuencia, las interacciones entre componentes para un mensaje con fotografía y la estrategia de fusión; los fragmentos marcados como opcionales solo se ejecutan cuando el mensaje incluye una fotografía y el componente multimodal está activado. El Anexo~H incluye el código del método que atiende cada mensaje y el de la búsqueda por similitud.

```latex
\begin{figure}[!htbp]
\centering
\caption{Diagrama de secuencia de la respuesta a un mensaje con fotografía}
\label{fig:secuencia}
\begin{tikzpicture}[
  font=\sffamily\tiny,
  every node/.append style={execute at begin node={\hyphenpenalty=10000\exhyphenpenalty=10000}},
  cabeza/.style={draw=black!35, fill=white, rounded corners=2pt, minimum width=17mm,
                 minimum height=12mm, align=center, text width=17mm, inner sep=1pt, line width=0.5pt},
  vida/.style={black!35, dashed, line width=0.5pt},
  llamada/.style={-{Stealth[length=1.5mm]}, line width=0.6pt, tinta},
  retorno/.style={-{Stealth[length=1.5mm, open]}, dashed, line width=0.5pt, tinta!70},
  activa/.style={fill=capaaplicacion, draw=tinta!60, line width=0.4pt},
  etiqueta/.style={above, inner sep=1.2pt, align=center, fill=white, fill opacity=0.85, text opacity=1},
  paso/.style={circle, fill=tinta, text=white, inner sep=0.6pt, font=\sffamily\tiny\bfseries, minimum size=3mm}
]
% Participantes: x de cada línea de vida
\def\xC{0.9} \def\xK{2.85} \def\xM{4.95} \def\xV{6.97} \def\xR{8.95} \def\xB{10.93} \def\xP{12.84}
\def\fin{-11.15}
\foreach \x/\p/\t in {\xC/usuario/Cliente, \xK/navegador/Canal (chat web o API), \xM/burbuja/Motor conversacional,
                      \xV/ojo/Componente multimodal, \xR/red/Recuperación (E5), \xB/bd/PostgreSQL + pgvector,
                      \xP/nube/Proveedor de modelos} {
  \node[cabeza] at (\x,0.75) {\vspace{4.5mm}\\\bfseries \t};
  \pic at (\x,1.07) {\p};
  \draw[vida] (\x,0.14) -- (\x,\fin);
}
% Activación del motor
\fill[activa] (\xM-0.08,-0.75) rectangle (\xM+0.08,-10.6);

% Fragmentos opcionales (solo con foto y visión activada)
\newcommand{\fragmento}[5]{%
  \draw[black!45, line width=0.5pt] (#1,#2) rectangle (#3,#4);
  \fill[black!45] (#1,#2) -- ++(0.55,0) -- ++(0,-0.18) -- ++(-0.13,-0.13) -- (#1,#2-0.31) -- cycle;
  \node[text=white, font=\sffamily\tiny\bfseries, anchor=west] at (#1+0.02,#2-0.155) {opt};
  \node[anchor=west, text=black!65] at (#1+0.6,#2-0.16) {#5};
}
\fragmento{4.5}{-2.0}{13.8}{-4.35}{[foto adjunta y visión activada]}
\fragmento{4.5}{-5.92}{11.5}{-7.4}{[hay vector CLIP]}

% Mensajes (y decrece hacia abajo)
\draw[llamada] (\xC,-0.35) -- node[etiqueta] {texto y foto} (\xK,-0.35);
\draw[llamada] (\xK,-0.8) -- node[etiqueta] {responder(negocio, texto, canal, conversación, imagen)} (\xM-0.08,-0.8);
\draw[llamada] (\xM+0.08,-1.3) -- node[etiqueta, pos=0.75] {conversación y últimos 10 turnos} (\xB,-1.3);
\draw[retorno] (\xB,-1.65) -- node[etiqueta, pos=0.75] {historial} (\xM+0.08,-1.65);
\draw[llamada] (\xM+0.08,-2.65) -- node[etiqueta] {analizar(imagen)} (\xV,-2.65);
\draw[llamada] (\xV,-3.0) -- node[etiqueta, pos=0.6] {imagen + esquema JSON} (\xP,-3.0);
\draw[retorno] (\xP,-3.35) -- node[etiqueta, pos=0.6] {descripción estructurada} (\xV,-3.35);
\draw[llamada] (\xV,-3.62) -- ++(0.45,0) -- ++(0,-0.22) node[right, pos=0.5, text=tinta] {vector CLIP (512 dim.)} -- (\xV,-3.84);
\draw[retorno] (\xV,-4.12) -- node[etiqueta] {descripción + vector} (\xM+0.08,-4.12);
\draw[llamada] (\xM+0.08,-4.75) -- node[etiqueta, pos=0.4] {consulta = mensajes del cliente + descripción} (\xR,-4.75);
\draw[llamada] (\xR,-5.1) -- node[etiqueta] {k vecinos por coseno (E5)} (\xB,-5.1);
\draw[retorno] (\xB,-5.42) -- node[etiqueta] {ranking textual} (\xR,-5.42);
\draw[retorno] (\xR,-5.72) -- (\xM+0.08,-5.72);
\draw[llamada] (\xM+0.08,-6.4) -- node[etiqueta, pos=0.65] {fotos más parecidas (CLIP)} (\xB,-6.4);
\draw[retorno] (\xB,-6.72) -- node[etiqueta, pos=0.65] {ranking visual} (\xM+0.08,-6.72);
\draw[llamada] (\xM+0.08,-6.98) -- ++(0.45,0) -- ++(0,-0.25) node[right, pos=0.5, text=tinta] {fusión RRF y 5 primeros} -- (\xM+0.08,-7.23);
\draw[llamada] (\xM+0.08,-7.7) -- node[etiqueta, pos=0.65] {precio y stock vigentes} (\xB,-7.7);
\draw[retorno] (\xB,-8.02) -- node[etiqueta, pos=0.65] {fichas de producto y políticas} (\xM+0.08,-8.02);
\draw[llamada] (\xM+0.08,-8.5) -- node[etiqueta, pos=0.5] {instrucciones del sistema + historial (temperatura 0)} (\xP,-8.5);
\draw[retorno] (\xP,-8.85) -- node[etiqueta, pos=0.5] {respuesta, tokens y versión del modelo} (\xM+0.08,-8.85);
\draw[llamada] (\xM+0.08,-9.3) -- node[etiqueta, pos=0.65] {mensajes y registro de métricas} (\xB,-9.3);
\draw[retorno] (\xM-0.08,-9.85) -- node[etiqueta] {respuesta y métricas} (\xK,-9.85);
\draw[retorno] (\xK,-10.3) -- node[etiqueta] {respuesta} (\xC,-10.3);
\end{tikzpicture}
\notafig{Notación del diagrama de secuencia: las flechas continuas son llamadas; las discontinuas, sus respuestas; la barra vertical del motor indica el tiempo en que está activo. ``opt'' marca un fragmento que se ejecuta solo si se cumple la condición indicada entre corchetes. Sin fotografía, el motor omite el primer fragmento y busca solo el mensaje del cliente.}{Elaboración propia.}
\end{figure}
```

Para cada mensaje, el motor ejecuta los siguientes pasos dentro de una única transacción de la base de datos:

```latex
\begin{enumerate}[leftmargin=1.2cm,itemsep=4pt]
  \item \textbf{Contexto de la conversación.} Obtiene la conversación indicada por el canal, o crea una nueva, y recupera sus últimos diez turnos, que forman el historial que recibe el modelo. Guarda el mensaje del cliente y, si la configuración lo permite, su fotografía en el almacenamiento local.
  \item \textbf{Análisis de la imagen.} Si el mensaje incluye una fotografía y el componente multimodal está activado, la analiza según la sección~\ref{sec:multimodal}.
  \item \textbf{Recuperación.} Forma la consulta concatenando el mensaje anterior y el actual del cliente, $q_t = m_{t-1} \Vert m_t$, de modo que las preguntas que continúan una conversación (``¿y en negro?'') conserven su referente; si hay una descripción de la fotografía, también la concatena. La consulta se representa con multilingual-E5, que distingue las consultas de los documentos mediante los prefijos \textit{query:} y \textit{passage:} (Wang et al., 2024), y la representación se normaliza a norma uno. Como los vectores del índice también están normalizados, la similitud coseno entre la consulta $q$ y un producto $d$ se reduce a un producto escalar, que PostgreSQL calcula a partir del operador de distancia coseno de pgvector:
  \begin{equation}
  \mathrm{sim}(q, d) = \frac{\mathbf{e}_q \cdot \mathbf{e}_d}{\lVert \mathbf{e}_q \rVert \, \lVert \mathbf{e}_d \rVert} = \mathbf{e}_q \cdot \mathbf{e}_d = 1 - \delta_{\cos}(\mathbf{e}_q, \mathbf{e}_d),
  \label{eq:coseno}
  \end{equation}
  donde $\mathbf{e}_q$ y $\mathbf{e}_d$ son las representaciones de la consulta y del producto, y $\delta_{\cos}$ es la distancia coseno. La búsqueda es exacta, sin índice aproximado, porque el catálogo de un microemprendimiento tiene decenas o cientos de productos y la búsqueda exacta es determinista, lo que favorece la reproducibilidad. Los empates se resuelven por el identificador del producto. Sin fotografía, el motor entrega al modelo los cinco productos más similares; con fotografía, aplica la estrategia de la sección~\ref{subsec:fusion}. Las políticas del negocio, que son pocas y breves, se entregan siempre.
  \item \textbf{Datos vigentes.} El texto indexado de cada producto contiene solo su descripción; el precio y el stock de cada variante se leen de la base de datos en el momento de responder, en el orden de la recuperación. Así, un cambio de stock se refleja de inmediato en las respuestas sin reconstruir el índice.
  \item \textbf{Aumento del contexto.} Construye las instrucciones del sistema a partir de una plantilla versionada con cinco variables: el nombre del negocio, el tono configurado, la sección de la fotografía, las fichas de los productos recuperados y las políticas. Cada ficha incluye un código interno del producto, su nombre, precio, categoría, descripción, características y la lista de variantes con su stock o la marca ``agotado'' y su precio propio, si lo tiene.
  \item \textbf{Generación.} Envía al proveedor las instrucciones y el historial, más el mensaje actual, con temperatura cero y un máximo de 1024 tokens de salida.
  \item \textbf{Derivación, fotos y catálogo.} Si la respuesta trae la marca de derivación, la quita del texto, registra el aviso para el dueño y agrega al final de la respuesta cómo continuar con el negocio, según la sección~\ref{subsec:derivacion}. Del mismo modo, quita las marcas de fotos y de catálogo, adjunta las fotografías de los productos indicados y agrega el enlace al catálogo web, según la sección~\ref{subsec:fotos}.
  \item \textbf{Registro.} Guarda la respuesta, con los productos cuyas fotos la acompañan, y una fila de métricas con el tiempo total, desde la recepción hasta el envío, y el de cada etapa (análisis de imagen, recuperación y generación), medidos con el reloj monotónico del sistema; los tokens de entrada, de salida y de razonamiento, separando los del análisis de la imagen; el costo estimado; el modelo y la versión que reportó el proveedor; los productos recuperados con su puntaje; el motivo de la derivación, si la hubo; y la huella de la configuración (RF08).
\end{enumerate}
```

El costo de cada respuesta suma los tokens de todas las llamadas al modelo que la produjeron, es decir, la del análisis de la imagen, si la hubo, y la de la generación, según la Ecuación~\ref{eq:costo}:

```latex
\begin{equation}
C = \frac{T_{\mathrm{ent}} \, p_{\mathrm{ent}} + T_{\mathrm{sal}} \, p_{\mathrm{sal}}}{10^{6}} \cdot \mathit{tc},
\label{eq:costo}
\end{equation}

\noindent donde $T_{\mathrm{ent}}$ y $T_{\mathrm{sal}}$ son los tokens de entrada y de salida, incluidos en estos últimos los de razonamiento, que el proveedor cobra como salida; $p_{\mathrm{ent}}$ y $p_{\mathrm{sal}}$ son los precios en dólares por millón de tokens del modelo configurado; y $\mathit{tc}$ es el tipo de cambio en soles por dólar, registrado con su fecha y fuente. El indicador D1.5 agrega estos costos por conversación.
```

Las instrucciones del sistema restringen al agente a la información del catálogo y de las políticas que recibe, con el fin de reducir las alucinaciones, es decir, las respuestas plausibles pero falsas (Gao et al., 2023). Además, le indican ofrecer alternativas con stock cuando una variante está agotada, no mostrar los códigos internos de los productos, indicar qué productos mostrar con foto y derivar al dueño del negocio las conversaciones que el agente no debe cerrar. Si el proveedor del modelo falla, ya sea por un error de red, por exceder el tiempo de espera o por una respuesta vacía o bloqueada, el cliente recibe un mensaje de disculpa y la falla queda registrada con su detalle, de modo que también se contabiliza en las pruebas.

### Derivación al dueño {#subsec:derivacion}

La venta se cierra fuera del agente, porque el pago y la entrega están fuera del alcance del estudio; en el proceso actual, el cliente pasa a WhatsApp para acordarlos con el dueño (sección~\ref{subsec:caracterizacion}). La derivación (RF09) conecta ambos momentos: cuando el cliente decide comprar, pide hablar con una persona o pregunta algo que la información del negocio no cubre, el agente responde con normalidad y añade al final una marca con el motivo, compra o consulta, y un resumen de una línea con el producto, la talla, el color y la cantidad, o con lo que el cliente necesita. La marca viaja en la misma respuesta del modelo, sin una llamada adicional al proveedor, de modo que la derivación no agrega tiempo ni costo de generación.

El motor quita la marca antes de que el cliente vea la respuesta, incluso si llega incompleta por el límite de tokens, y registra un aviso con un código corto de cinco caracteres. El texto que se agrega a la respuesta no lo escribe el modelo, sino una plantilla versionada: si el negocio registró su WhatsApp, el cliente recibe un enlace que abre la conversación con el número del negocio y un mensaje ya escrito con el código; si no lo registró, el agente le ofrece dejar su número. Así, el modelo nunca genera números de contacto, que podrían ser inventados. Cada conversación tiene a lo más un aviso pendiente: los mensajes siguientes actualizan su resumen y solo vuelven a notificar al dueño cuando una consulta pasa a ser una compra.

El dueño recibe el aviso en la sección de avisos del panel, donde puede leer la conversación completa, y, si vinculó su cuenta de Telegram, también como mensaje del bot del negocio, con el resumen, el código y el enlace a la conversación. El envío al dueño ocurre en segundo plano, después de guardar la respuesta, por lo que no forma parte del tiempo de respuesta que mide D1.3; una falla del envío queda anotada en el aviso y no afecta al cliente. Las conversaciones de la evaluación y de la prueba de carga registran sus avisos sin enviarlos. El canal de avisos se declara como una interfaz, al igual que el proveedor de modelos y los codificadores, de modo que reemplazar Telegram por otro medio no modifica el motor (RC04).

Para comprobar que el modelo marca la derivación solo cuando corresponde, se enviaron a Gemini 3.5 Flash-Lite, con temperatura cero y el catálogo de demostración, ocho mensajes de prueba: dos decisiones de compra, una pregunta sin dato en el catálogo, un pedido de hablar con una persona y cuatro consultas de preventa que el agente sí puede responder, entre ellas un saludo. En una primera versión de las instrucciones, el modelo derivó a veces como compra una pregunta de disponibilidad cuando él mismo cerraba su respuesta preguntando si el cliente quería el producto (39 de 40 aciertos en cinco corridas). Se agregó la regla de que preguntar por disponibilidad, precio o talla no es decidir comprar, y que el agente debe esperar la respuesta del cliente antes de derivar; con la versión final, el modelo asignó el motivo esperado en los 40 casos de cinco corridas y no derivó ninguna de las consultas que podía responder (EV-07).

### Fotos de los productos y catálogo web {#subsec:fotos}

En el proceso actual, el dueño responde las consultas con el precio, las tallas y fotos de la prenda (Figura~\ref{fig:bpmn}). El agente hace lo mismo y, además, comparte un catálogo web del negocio (RF10), con dos marcas que, como la de derivación, viajan en la misma respuesta del modelo: al presentar o recomendar productos de la lista recibida, el modelo añade al final una marca con los códigos internos de hasta tres de ellos, en el orden en que los nombró; y cuando el cliente pide el catálogo o ver más modelos, añade una marca de catálogo. El motor quita ambas marcas, incluso si llegan incompletas, y solo acepta los códigos de los productos que se recuperaron para esa consulta, que son los únicos que el modelo vio: un código inventado o de otro negocio se descarta, y un producto sin foto no se muestra. Tampoco repite las fotos que ya envió en la conversación, y repone en el historial las marcas de los mensajes anteriores para que el modelo sepa qué fotos mostró. Los productos mostrados se guardan con la respuesta.

Cada canal presenta las fotos a su manera. El chat web las muestra debajo de la respuesta como tarjetas con la fotografía, el nombre y el precio, que enlazan con la ficha del producto en el catálogo web; el bot de Telegram las envía después del texto, una sola como foto y varias como álbum, con el nombre y el precio como leyenda. El precio que se muestra es el del producto o, si una variante con stock cuesta menos, el menor precio precedido de ``desde''.

El catálogo web es una página pública que la plataforma genera a partir de los productos registrados en el panel, sin trabajo adicional del dueño. Agrupa los productos por categoría, con su fotografía, precio, descripción, tallas y colores, y distingue los que tienen stock de los agotados; termina con las políticas del negocio. Si el negocio registró su WhatsApp, cada producto ofrece un botón para pedirlo con un mensaje ya escrito, y la página se puede imprimir o guardar como PDF para compartirla como archivo. Igual que el contacto de la derivación, el enlace al catálogo sale de una plantilla versionada y no del modelo, que tiene prohibido escribir enlaces.

Las fotos y el enlace se agregan después de medir la respuesta: el tiempo que registra D1.3 termina cuando el texto está listo, como hasta ahora, y la descarga de las fotos corre por cuenta del navegador del cliente o, en Telegram, del bot, al igual que el envío del texto. Las marcas no agregan llamadas al proveedor, aunque sí algunos tokens de salida, que se registran en el costo de cada respuesta.

Para comprobar las marcas con el modelo real, se enviaron a Gemini 3.5 Flash-Lite, con temperatura cero y el catálogo de demostración, ocho mensajes de prueba en cinco corridas: tres pedidos de productos concretos, dos pedidos del catálogo, dos consultas sin productos (una de envíos y un saludo) y una pregunta de seguimiento sobre un producto cuya foto ya se había enviado. El modelo marcó las fotos y el catálogo como se esperaba en 40 de 40 casos, sin escribir códigos ni enlaces en el texto. En la pregunta de seguimiento, el modelo ofreció con su foto otro producto con stock, pero volvió a marcar a veces la foto ya enviada; como el motor la descarta, la regla de no repetir no depende del modelo. Con la quinta versión de las instrucciones se repitió la comprobación de la derivación de la sección~\ref{subsec:derivacion}, con 39 de 40 aciertos: en una corrida, el modelo respondió que no tenía el dato sobre el cuidado de una prenda, pero no derivó la consulta (EV-08). En ese caso el cliente recibe una respuesta veraz, pero el dueño no recibe el aviso.

```latex
%------------------------------------------------------------------------------
```
## Diseño del módulo de personalización sin código (OE2) {#sec:personalizacion}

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
### Indexación del catálogo

El indexador mantiene sincronizado el índice vectorial con el catálogo. Para cada producto construye un texto con su nombre, su categoría, su descripción, sus características y los colores y tallas de sus variantes, por ejemplo: ``Polo básico cuello redondo. Categoría: polos. Polo clásico de manga corta\ldots. material: algodón peinado 30/1; cuello: redondo. Colores: negro, blanco. Tallas: S, M, L''. El texto excluye a propósito el precio y el stock, que cambian con frecuencia y se leen de la base al responder. El texto se representa con multilingual-E5 con el prefijo de documento; cada política se representa como su tipo seguido de su texto; y cada fotografía del catálogo se representa con CLIP.

La actualización del índice es incremental y ocurre en la misma transacción que el cambio que la origina: guardar un producto vuelve a representar su texto, subir una fotografía la representa, y eliminar un producto o una fotografía elimina sus vectores. Por ello, el agente usa cualquier cambio desde la siguiente respuesta. Los cambios de stock no requieren esta actualización. Cuando se cambia el modelo de representación, una orden de mantenimiento reconstruye el índice completo del negocio.

### Prototipo navegable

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

El prototipo navegable reproduce, con el diseño visual definitivo y datos de ejemplo, el recorrido completo del microemprendedor: el registro de su negocio, la página de inicio, el alta de un producto desde una fotografía, la revisión de los datos que propone el componente multimodal, el catálogo, la actualización del stock, la configuración del negocio y la vista previa del agente. Se recorre en un navegador web, tanto en escritorio como en un teléfono móvil, y permite revisar el flujo de configuración con el grupo de validación sin depender del servidor del PMV. La Figura~\ref{fig:prototipo} muestra cuatro de sus pantallas en la versión para teléfono móvil.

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
### Panel de configuración del PMV {#subsec:panel}

El panel de configuración del PMV implementa el flujo del prototipo. El microemprendedor crea su cuenta y su negocio desde el propio panel, sin intervención de un técnico (RF01), con la pantalla de registro de la Figura~\ref{fig:panel}a, y accede con un usuario y una contraseña; el manual de usuario del Anexo~I describe cada paso. El panel se organiza en seis secciones:

<!-- lista: itemize [leftmargin=1.2cm,itemsep=4pt] -->
- **Inicio:** resume el estado del negocio (productos, variantes agotadas, conversaciones de los últimos siete días y tiempo medio de respuesta), grafica las conversaciones por día, lista las últimas consultas de los clientes y presenta los pasos que faltan para que el agente responda correctamente, con un enlace a cada uno (Figura~\ref{fig:panel}b).
- **Productos:** muestra el catálogo con su fotografía, precio y stock, con búsqueda y filtros por categoría, productos agotados y productos sin foto (Figura~\ref{fig:panel}c). El alta de un producto puede partir de una fotografía (Figura~\ref{fig:panel}e): el componente multimodal propone el nombre, la categoría, los colores y las características, y el microemprendedor los revisa, los corrige y completa el precio y el stock en la ficha del producto (Figura~\ref{fig:panel}d; RF03). Para registrar el catálogo de una vez, el microemprendedor puede subir hasta 20 fotografías, una por producto: el componente las analiza en paralelo y el panel las presenta en una sola página de revisión, en la que basta completar el precio y las unidades de cada producto, con una variante por cada combinación de talla y color; los productos sin precio quedan pendientes para después (Figura~\ref{fig:panel_sprint5}b). La misma sección enlaza con el catálogo web que la plataforma genera con esos productos (RF10; Figura~\ref{fig:panel_sprint5}c).
- **Stock:** reúne todas las variantes del catálogo para actualizar sus existencias en una sola operación (Figura~\ref{fig:panel}f).
- **Avisos:** lista las conversaciones que el agente derivó al dueño, primero las pendientes, con el motivo, el código, el resumen y el enlace a la conversación completa; el dueño marca cada aviso como atendido. En la misma sección registra el WhatsApp del negocio y vincula su Telegram para recibir los avisos (RF09). El menú muestra cuántos avisos están pendientes (Figura~\ref{fig:panel_sprint5}a).
- **Mi negocio:** permite editar el nombre del negocio, el tono de comunicación y las políticas de envío, horario, pagos y cambios, con ejemplos de redacción en cada campo (Figura~\ref{fig:panel}g).
- **Probar asistente:** ofrece una vista previa del chat con el catálogo vigente, que muestra además el tiempo y el costo de cada respuesta, y los enlaces del chat y del catálogo web para compartirlos con los clientes; el primero lleva al chat web de la Figura~\ref{fig:panel}h.
<!-- fin de lista -->

La Figura~\ref{fig:panel} muestra las pantallas del panel en funcionamiento, capturadas en un navegador de escritorio con el negocio de demostración, junto con el chat web que usa el cliente. El diseño es adaptable: en un teléfono móvil, el menú lateral se convierte en una barra de navegación inferior y las tarjetas se reorganizan en una columna.

```latex
\begin{figure}[p]
\centering
\caption{Pantallas del PMV en funcionamiento en un navegador de escritorio}
\label{fig:panel}
\newcommand{\captura}[2]{%
  \begin{minipage}[t]{0.488\linewidth}\centering
  {\setlength{\fboxsep}{0pt}\setlength{\fboxrule}{0.4pt}\fbox{\includegraphics[width=\dimexpr\linewidth-0.8pt\relax,height=4.1cm,keepaspectratio]{figuras/#1}}}\\[2pt]{\scriptsize #2}
  \end{minipage}}
\captura{panel_registro.png}{(a) Registro del negocio}\hfill
\captura{panel_inicio.png}{(b) Inicio}\\[8pt]
\captura{panel_productos.png}{(c) Productos}\hfill
\captura{panel_producto.png}{(d) Edición de un producto}\\[8pt]
\captura{panel_desde_foto.png}{(e) Alta desde una fotografía}\hfill
\captura{panel_stock.png}{(f) Stock}\\[8pt]
\captura{panel_negocio.png}{(g) Mi negocio}\hfill
\captura{chat_cliente_recorte.png}{(h) Chat web del cliente}
\notafig{Capturas del PMV en ejecución con el catálogo ficticio de demostración, a 1366 × 860 píxeles. En (b), los indicadores y el gráfico se calculan del registro de métricas; en (h), debajo de la respuesta, la vista previa muestra el tiempo, los tokens, el costo y el modelo de esa respuesta.}{Elaboración propia.}
\end{figure}

\begin{figure}[!htbp]
\centering
\caption{Pantallas de la derivación al dueño, el alta en lote y el catálogo web}
\label{fig:panel_sprint5}
\newcommand{\captura}[2]{%
  \begin{minipage}[t]{0.62\linewidth}\centering
  {\setlength{\fboxsep}{0pt}\setlength{\fboxrule}{0.4pt}\fbox{\includegraphics[width=\dimexpr\linewidth-0.8pt\relax,keepaspectratio]{figuras/#1}}}\\[2pt]{\scriptsize #2}
  \end{minipage}}
\captura{panel_avisos.png}{(a) Avisos}\\[8pt]
\captura{panel_revisar.png}{(b) Revisión de productos cargados en lote}\\[8pt]
\captura{catalogo_web.png}{(c) Catálogo web del negocio}
\notafig{Capturas del PMV en ejecución con el catálogo ficticio de demostración, a 1366 × 860 píxeles. En (a), los dos avisos se generaron con consultas de prueba que el agente derivó al dueño; en (b), los datos de cada producto los propuso el componente multimodal a partir de la foto, y el dueño completa el precio y las unidades.}{Elaboración propia.}
\end{figure}
```

Las contraseñas se almacenan derivadas con la función scrypt (Percival y Josefsson, 2016), con un costo de $N = 2^{14}$, $r = 8$ y $p = 1$ y una sal aleatoria por cuenta, y se comparan en tiempo constante. Al ingresar, la plataforma genera un testigo de sesión aleatorio de 256 bits, que entrega al navegador en una cookie inaccesible desde JavaScript y restringida al mismo sitio, y guarda en la base solo su resumen SHA-256, de modo que una copia de la base no permite suplantar una sesión. Cada sesión expira a los siete días y tiene además un testigo propio contra la falsificación de peticiones en sitios cruzados (CSRF), que el panel exige en cada operación que modifica datos.

```latex
%------------------------------------------------------------------------------
```
## Diseño del componente multimodal de análisis de imágenes (OE3) {#sec:multimodal}

### Procesamiento de las imágenes enviadas por el cliente

Cuando el cliente envía una fotografía, la plataforma verifica su formato por la firma de los primeros bytes del archivo, sin confiar en el tipo que declara el navegador, y acepta solo imágenes JPG, PNG o WEBP de hasta 5~MB. Luego, el componente multimodal, cuyo código está en el Anexo~H, la analiza por dos rutas complementarias, que la Figura~\ref{fig:multimodal} representa:

<!-- lista: itemize [leftmargin=1.2cm,itemsep=4pt] -->
- **Ruta textual: descripción estructurada.** El modelo multimodal describe la imagen y devuelve un objeto JSON que cumple el esquema de la Tabla~\ref{tab:esquema}. El esquema se envía al proveedor como restricción de la salida, con temperatura cero, y la respuesta se valida antes de usarla. La descripción, la categoría, los colores y las características se convierten en un texto que se concatena a la consulta y se busca con multilingual-E5. La resolución con que el modelo procesa la imagen se fija por configuración, porque determina los tokens que consume el análisis y, con ellos, su costo.
- **Ruta visual: representación con CLIP.** El modelo CLIP ViT-B/32 proyecta la imagen en un vector normalizado de 512 dimensiones, en el espacio compartido de imágenes y textos en que fue entrenado (Radford et al., 2021). El vector se compara con los de las fotografías del catálogo, que el indexador calcula cuando el microemprendedor las sube.
<!-- fin de lista -->

```latex
\begin{figure}[!htbp]
\centering
\caption{Rutas de análisis de la fotografía y fusión de rankings}
\label{fig:multimodal}
\begin{tikzpicture}[
  font=\sffamily\tiny,
  every node/.append style={execute at begin node={\hyphenpenalty=10000\exhyphenpenalty=10000}},
  caja/.style={draw=black!35, fill=white, rounded corners=3pt, minimum width=25mm, minimum height=23mm,
               line width=0.5pt},
  texto/.style={align=center, text width=23mm, anchor=north, inner sep=0pt, text=tinta},
  ruta/.style={rounded corners=5pt, line width=0.5pt},
  flujo/.style={-{Stealth[length=1.6mm]}, line width=0.7pt, tinta!80},
  dato/.style={font=\sffamily\tiny, text=black!65, align=center, inner sep=1.5pt},
  titulo/.style={font=\sffamily\scriptsize\bfseries, text=tinta, anchor=north west, inner sep=0pt}
]
% etapa{nombre}{x}{y}{pictograma}{título}{detalle}: caja de 25 x 23 mm centrada en (x,y)
\newcommand{\etapa}[6]{%
  \node[caja] (#1) at (#2,#3) {};
  \pic at (#2,#3+0.78) {#4};
  \node[texto] at (#2,#3+0.4) {{\bfseries\scriptsize #5}\\[2pt]{\color{black!60}#6}};
}
\def\xF{1.3} \def\xA{4.05} \def\xB{6.8} \def\xC{9.55} \def\xL{11.3} \def\xR{12.85}
\def\yT{1.95} \def\yV{-1.95}

% Rutas (bandas): 0.15 cm debajo de las cajas y 0.5 cm arriba para el título
\fill[capaia, ruta] (2.68,\yT-1.3) rectangle (10.92,\yT+1.65);
\node[titulo] at (2.8,\yT+1.53) {Ruta textual};
\fill[capacanales, ruta] (2.68,\yV-1.3) rectangle (10.92,\yV+1.65);
\node[titulo] at (2.8,\yV+1.53) {Ruta visual};

% Entradas
\etapa{foto}{\xF}{0}{foto}{Foto del cliente}{JPG, PNG o WEBP,\\ hasta 5 MB}
\node[caja, minimum height=17mm] (texto) at (\xB,4.95) {};
\pic at (\xB,5.4) {burbuja};
\node[texto] at (\xB,5.05) {{\bfseries\scriptsize Mensaje}\\[2pt]{\color{black!60}texto del cliente,\\ si lo hay}};
% Ruta textual
\etapa{mm}{\xA}{\yT}{nube}{Modelo\\ multimodal}{descripción en\\ JSON validada}
\etapa{e5}{\xB}{\yT}{red}{E5 (consulta)}{mensaje + descripción\\ $\rightarrow$ vector de 768 dim.}
\etapa{bt}{\xC}{\yT}{bd}{Búsqueda\\ textual}{10 productos más\\ cercanos por coseno}
% Ruta visual
\etapa{clip}{\xA}{\yV}{red}{CLIP ViT-B/32}{vector normalizado\\ de 512 dim.}
\etapa{bv}{\xC}{\yV}{bd}{Búsqueda\\ visual}{10 productos, cada uno\\ por su foto más parecida}
% Fusión y salida
\etapa{rrf}{\xR}{0}{engranaje}{Fusión RRF}{constante $k = 60$}
\etapa{top}{\xR}{3.15}{etiqueta}{5 productos}{al contexto, con precio\\ y stock vigentes}

% Flujos
\draw[flujo] (foto.north) |- (mm.west);
\draw[flujo] (foto.south) |- (clip.west);
\draw[flujo] (texto.south) -- (e5.north);
\draw[flujo] (mm) -- (e5);
\draw[flujo] (e5) -- (bt);
\draw[flujo] (clip) -- node[dato, above] {vector de la foto} (bv);
\draw[flujo] (bt.east) -- node[dato, above] {$R_t$} (\xL,\yT) |- ([yshift=4mm]rrf.west);
\draw[flujo] (bv.east) -- node[dato, below] {$R_v$} (\xL,\yV) |- ([yshift=-4mm]rrf.west);
\draw[flujo] (rrf) -- (top);

% Estrategias
\node[anchor=north west, align=left, text width=26mm, font=\sffamily\tiny, text=tinta, inner sep=0pt]
  at (\xL+0.35,-1.45)
  {\textbf{Estrategias}\\[2pt]
   clip: solo $R_v$\\[1pt]
   descripcion: solo $R_t$\\[1pt]
   fusion: RRF de $R_t$ y $R_v$\\[3pt]
   \textcolor{black!60}{Sin foto o con la visión desactivada, la ruta textual busca solo el mensaje.}};
\end{tikzpicture}
\notafig{$R_t$ y $R_v$ son los rankings de la ruta textual y de la ruta visual. La descripción generada por el modelo multimodal se entrega también al modelo que genera la respuesta. dim. = dimensiones.}{Elaboración propia.}
\end{figure}

\begin{table}[!htbp]
\centering
\caption{Esquema JSON de la descripción estructurada de una fotografía}
\label{tab:esquema}
\begin{tabular}{>{\raggedright\arraybackslash}p{2.4cm} >{\raggedright\arraybackslash}p{3.6cm} >{\raggedright\arraybackslash}p{6.7cm}}
\hline
\textbf{Campo} & \textbf{Tipo} & \textbf{Contenido} \\
\hline
categoria & Texto & Tipo de prenda o artículo (por ejemplo, casaca o zapatillas) \\
colores & Lista de textos & Colores visibles, del predominante al secundario \\
descripcion & Texto & Descripción breve del artículo: forma, material aparente y estilo \\
es\_moda & Lógico & Si la imagen muestra ropa, calzado o accesorios \\
atributos & Lista de pares (nombre, valor) & Características visibles, como el cuello, la manga o el estampado \\
\hline
\end{tabular}
\notatab{Todos los campos son obligatorios. Las características se piden como lista de pares y no como objeto libre, porque los esquemas de salida estructurada de los proveedores exigen propiedades conocidas. Para el alta de productos desde una fotografía (RF03) se usa un segundo esquema que añade el nombre propuesto y la talla, si es visible.}{Elaboración propia.}
\end{table}
```

Un producto puede tener varias fotografías en el catálogo. Para obtener un ranking de productos y no de fotografías, la ruta visual ubica cada producto según su fotografía más parecida a la del cliente:

```latex
\begin{equation}
s_v(p) = \max_{i \in I(p)} \; \mathbf{c}_q \cdot \mathbf{c}_i,
\label{eq:visual}
\end{equation}

\noindent donde $I(p)$ es el conjunto de fotografías del producto $p$, y $\mathbf{c}_q$ y $\mathbf{c}_i$ son las representaciones CLIP normalizadas de la fotografía del cliente y de la fotografía $i$ del catálogo. En la práctica, la búsqueda pide a la base de datos las $3n$ fotografías más parecidas, donde $n$ es el número de candidatos por ruta, y conserva la primera aparición de cada producto hasta completar $n$ productos.
```

Si alguna de las dos rutas falla, por ejemplo porque el proveedor no responde, el componente registra el error en la fila de métricas y continúa con la otra ruta; si ambas fallan, el motor responde solo con el texto del cliente. El mismo análisis estructurado se reutiliza en el panel para proponer los datos de un producto a partir de su fotografía (RF03). Las fotografías de los clientes se guardan solo en el almacenamiento local del servidor, y su conservación puede desactivarse por configuración.

### Estrategias de fusión visual--textual {#subsec:fusion}

Las dos rutas aportan información distinta: la descripción contiene atributos explícitos, como el color o el tipo de prenda, que pueden contrastarse con el texto del catálogo, mientras que la representación visual capta la apariencia del producto aunque el catálogo no la describa con palabras. Sean $q$ la consulta formada por los mensajes del cliente, $d$ la descripción generada de la fotografía, $R_t^{\,n}(x)$ los $n$ productos más similares al texto $x$ según la Ecuación~\ref{eq:coseno} y $R_v^{\,n}$ los $n$ productos con mayor $s_v$ según la Ecuación~\ref{eq:visual}. El componente admite tres estrategias para obtener los $k = 5$ productos que recibe el modelo:

<!-- lista: itemize [leftmargin=1.2cm,itemsep=4pt] -->
- **Solo visual** (*clip*): $\mathcal{P} = R_v^{\,k}$. La fotografía se busca únicamente por imagen; el texto del cliente llega al modelo que responde, pero no a la búsqueda, porque un texto genérico, como ``¿tienen algo así?'', añadiría productos sin relación con la fotografía.
- **Solo descripción** (*descripcion*): $\mathcal{P} = R_t^{\,k}(q \Vert d)$. Se busca la consulta del cliente junto con la descripción generada.
- **Fusión** (*fusion*): $\mathcal{P} = \mathrm{primeros}_k\big(\mathrm{RRF}(R_t^{\,n}(q \Vert d),\, R_v^{\,n})\big)$, con $n = 10$ candidatos por ruta. La fusión por rango recíproco asigna a cada producto $p$ la puntuación de la Ecuación~\ref{eq:rrf}:
<!-- fin de lista -->

```latex
\begin{equation}
\mathrm{RRF}(p) = \sum_{r \in R} \frac{1}{k_{\mathrm{RRF}} + \mathrm{pos}_r(p)},
\label{eq:rrf}
\end{equation}

\noindent donde $R$ es el conjunto de rankings, $\mathrm{pos}_r(p)$ es la posición, contada desde uno, del producto $p$ en el ranking $r$, y un producto ausente de un ranking no suma por él. La constante $k_{\mathrm{RRF}}$ atenúa la ventaja de las primeras posiciones; se adoptó el valor de 60 propuesto por sus autores (Cormack et al., 2009). La fusión opera sobre las posiciones y no sobre los puntajes, por lo que no requiere que las similitudes de E5 y de CLIP, que tienen distribuciones distintas, estén en la misma escala. Como la combinación se realiza sobre los resultados de cada modalidad y no sobre sus representaciones, corresponde a una fusión tardía (Baltrušaitis et al., 2019), que no exige entrenar un modelo conjunto y permite medir por separado el aporte de cada ruta. La Figura~\ref{fig:rrf} especifica el procedimiento, incluida la regla de desempate que hace determinista el resultado, y el Anexo~H presenta su implementación.

\begin{figure}[!htbp]
\centering
\caption{Procedimiento de fusión de rankings con RRF}
\label{fig:rrf}
\begin{minipage}{0.9\linewidth}
\hrule\vspace{4pt}
\small
\begin{algorithmic}[1]
\Require rankings $R = (r_1, \ldots, r_m)$ de productos; constante $k_{\mathrm{RRF}}$
\Ensure lista de productos ordenada por puntuación RRF
\State $S \gets$ diccionario vacío \Comment{puntuación acumulada}
\State $B \gets$ diccionario vacío \Comment{mejor posición alcanzada}
\For{cada ranking $r \in R$}
  \For{cada producto $p$ en la posición $j = 1, 2, \ldots$ de $r$}
    \State $S[p] \gets S[p] + 1/(k_{\mathrm{RRF}} + j)$ \Comment{$S[p] = 0$ si es nuevo}
    \State $B[p] \gets \min(B[p], j)$
  \EndFor
\EndFor
\State ordenar los productos por $S[p]$ descendente; desempatar por $B[p]$ ascendente y luego por identificador ascendente
\State \Return la lista ordenada
\end{algorithmic}
\vspace{2pt}\hrule
\end{minipage}
\notafig{El motor toma los $k = 5$ primeros productos de la lista. El desempate por la mejor posición favorece al producto que alguna ruta ubicó más arriba; el desempate final por identificador garantiza el mismo resultado en cada ejecución.}{Elaboración propia, a partir de Cormack et al. (2009).}
\end{figure}
```

La Tabla~\ref{tab:rrf} ilustra el cálculo con dos rankings de cinco productos. El producto P7, segundo en la ruta textual y primero en la visual, supera a P3, que encabeza la ruta textual pero es tercero en la visual: aparecer arriba en ambas rutas pesa más que liderar una sola. P2, que solo aparece en la ruta visual, queda en cuarto lugar; P5 y P9 empatan en puntuación y mejor posición, y el desempate por identificador deja a P9 fuera de los cinco productos entregados al modelo.

```latex
\begin{table}[!htbp]
\centering
\caption{Ejemplo del cálculo de la fusión RRF con $k_{\mathrm{RRF}} = 60$}
\label{tab:rrf}
\small
\begin{tabular}{>{\centering\arraybackslash}p{1.8cm} >{\centering\arraybackslash}p{1.7cm} >{\centering\arraybackslash}p{1.7cm} >{\centering\arraybackslash}p{1.6cm} >{\centering\arraybackslash}p{1.6cm} >{\centering\arraybackslash}p{1.4cm} >{\centering\arraybackslash}p{1.3cm}}
\hline
\textbf{Producto} & \textbf{Posición en $\boldsymbol{R_t}$} & \textbf{Posición en $\boldsymbol{R_v}$} & \textbf{Aporte $\boldsymbol{R_t}$} & \textbf{Aporte $\boldsymbol{R_v}$} & \textbf{RRF} & \textbf{Puesto} \\
\hline
P7 & 2 & 1 & 16.129 & 16.393 & 32.522 & 1 \\
P3 & 1 & 3 & 16.393 & 15.873 & 32.266 & 2 \\
P1 & 3 & 5 & 15.873 & 15.385 & 31.258 & 3 \\
P2 & -- & 2 & -- & 16.129 & 16.129 & 4 \\
P5 & -- & 4 & -- & 15.625 & 15.625 & 5 \\
P9 & 4 & -- & 15.625 & -- & 15.625 & 6 \\
P4 & 5 & -- & 15.385 & -- & 15.385 & 7 \\
\hline
\end{tabular}
\notatab{El aporte de cada ranking es $1/(60 + \mathrm{pos})$; aportes y puntuaciones multiplicados por $10^{3}$. Rankings de ejemplo: $R_t = (\mathrm{P3}, \mathrm{P7}, \mathrm{P1}, \mathrm{P9}, \mathrm{P4})$ y $R_v = (\mathrm{P7}, \mathrm{P2}, \mathrm{P3}, \mathrm{P5}, \mathrm{P1})$. Valores obtenidos con la función de fusión del PMV.}{Elaboración propia.}
\end{table}

```
### Integración con la generación de la respuesta

La sección de la fotografía en las instrucciones del sistema depende del resultado del análisis. Si hay descripción, el modelo recibe la descripción automática, con una advertencia cuando la fotografía no parece mostrar un artículo de moda; si solo se ejecutó la ruta visual, recibe la indicación de que los productos están ordenados por parecido visual y de que no debe afirmar detalles de la fotografía que no conoce; y si el componente está desactivado, recibe la indicación de que el cliente envió una fotografía que no puede ver, para que le pida describirla. Las instrucciones le piden comparar la fotografía con los productos listados y ofrecer solo los que de verdad se parezcan.

El componente se activa o desactiva por configuración: desactivado, la fotografía se ignora y el agente responde solo con el texto del cliente, lo que permite medir la ganancia multimodal D3.3 sobre las mismas consultas. La estrategia definitiva se elige con el subconjunto de desarrollo del corpus, junto con el modelo y la resolución, según el procedimiento de la sección~\ref{sec:metodologia}.

```latex
%------------------------------------------------------------------------------
```
## Construcción del producto mínimo viable funcional {#sec:construccion}

### Canales e interfaz de mensajes {#subsec:canales}

Los canales son la única vía por la que los clientes y el microemprendedor llegan a la plataforma. La Tabla~\ref{tab:rutas} resume las rutas HTTP que exponen. El chat web y el panel son páginas HTML; la API de mensajes recibe un formulario con el texto, la fotografía opcional y el identificador de la conversación, y devuelve en JSON la respuesta, el identificador de la conversación y las métricas de la respuesta.

```latex
\begin{longtable}{>{\raggedright\arraybackslash}p{1.75cm}
                  >{\raggedright\arraybackslash}p{4.75cm}
                  >{\raggedright\arraybackslash}p{6.7cm}}
\caption{Rutas HTTP de la plataforma}
\label{tab:rutas}\\
\hline
\textbf{Método} & \textbf{Ruta} & \textbf{Función} \\
\hline
\endfirsthead
\caption[]{Rutas HTTP de la plataforma (continuación)}\\
\hline
\textbf{Método} & \textbf{Ruta} & \textbf{Función} \\
\hline
\endhead
\hline
\endfoot
GET, POST & /chat/\{negocio\} & Chat web del cliente: muestra la conversación y responde cada mensaje con un fragmento HTML que htmx inserta en la página. \\
POST & /api/\{negocio\}/mensajes & API de mensajes: responde un mensaje de un canal y devuelve JSON con el texto y los productos cuyas fotos lo acompañan. La usan el bot de Telegram y la prueba de carga. \\
GET & /catalogo/\{negocio\} & Catálogo web del negocio, generado a partir de sus productos; se puede imprimir o guardar como PDF. \\
POST & /api/avisos/vincular & Registra el chat de Telegram del dueño a partir de un código de un solo uso generado en el panel; la usa el bot. \\
GET & /salud & Indica que la aplicación cargó los modelos y responde; la usa la comprobación de salud del contenedor. \\
GET, POST & /panel/registro, /panel/ingresar y /panel/salir & Creación de la cuenta y del negocio, inicio y cierre de sesión. \\
GET & /panel/\{negocio\} y sus secciones /productos, /stock, /avisos, /negocio y /probar, y /conversaciones/\{id\} & Páginas del panel; la última muestra una conversación derivada. \\
POST & /panel/\{negocio\} seguido de /productos, /imagenes, /stock, /nombre, /tono, /politicas, /whatsapp o /avisos & Operaciones que modifican el catálogo, la configuración o los avisos; exigen sesión y testigo CSRF. \\
POST & /panel/\{negocio\}/\allowbreak productos/desde-foto y /desde-fotos & Propuesta de uno o de varios productos a partir de sus fotografías. \\
GET, POST & /panel/\{negocio\}/\allowbreak productos/revisar & Revisión conjunta de las propuestas de varias fotografías; guarda las que tienen precio o descarta una. \\
\end{longtable}
\notatab{\{negocio\} es el identificador corto del negocio en la dirección web. Las rutas del panel verifican que el negocio corresponda a la cuenta de la sesión.}{Elaboración propia.}
```

El bot de Telegram no invoca al motor directamente, sino a la API de mensajes, igual que cualquier otro canal. Se ejecuta como un proceso independiente que consulta la API de bots de Telegram por sondeo largo, es decir, con peticiones que el servidor mantiene abiertas hasta 30~segundos mientras no hay mensajes nuevos (Telegram, s.~f.); descarga la fotografía de mayor resolución de cada mensaje y reenvía el texto y la fotografía a la API de mensajes. Así, el bot no carga los modelos de representación, y la misma API permite generar conversaciones simultáneas en la prueba de carga. Para mantener el contexto de cada cliente sin almacenar su identidad en Telegram (RC07), el bot identifica cada conversación con el seudónimo de la Ecuación~\ref{eq:hmac}:

```latex
\begin{equation}
\mathit{ref} = \mathrm{HMAC\text{-}SHA256}\big(K,\; \texttt{telegram:} \Vert \mathit{chat\_id}\big)_{1..40},
\label{eq:hmac}
\end{equation}

\noindent es decir, los primeros 40 caracteres hexadecimales del código de autenticación de mensajes HMAC (Krawczyk et al., 1997) del identificador del chat, calculado con la clave secreta $K$ del bot. Sin la clave no es posible recuperar el identificador del chat a partir del seudónimo ni calcular el seudónimo de otro chat. La orden \textit{/start} inicia una conversación nueva para el mismo seudónimo. Si la respuesta trae productos, el bot descarga sus fotos de la aplicación y las envía a Telegram después del texto (sección~\ref{subsec:fotos}); si ese envío falla, el cliente conserva el texto y la falla se registra.
```

El mismo bot entrega los avisos al dueño (sección~\ref{subsec:derivacion}). Para recibirlos, el dueño genera en el panel un enlace de Telegram que lleva un código aleatorio de 128 bits, de un solo uso y con vencimiento a los 30 minutos; al abrirlo, el bot recibe la orden */start* con el código y lo envía a la aplicación, que registra el chat del dueño. Es la única excepción a la seudonimización: el identificador del chat del dueño se guarda porque es el destino de los avisos, y se registra solo por su acción expresa. Del código se guarda únicamente su resumen SHA-256, como en las sesiones del panel. El envío de avisos solo usa el método de envío de mensajes de Telegram, que no compite con el sondeo largo del bot.

### Despliegue con contenedores

El PMV se despliega en un solo servidor con Docker (Merkel, 2014), mediante un archivo de composición que describe sus tres servicios, sus volúmenes y su orden de arranque, de modo que el entorno completo se reproduce con una sola orden. La Figura~\ref{fig:despliegue} muestra el despliegue, y el manual técnico del Anexo~J detalla la instalación, la configuración y la operación del PMV.

```latex
\begin{figure}[!htbp]
\centering
\caption{Diagrama de despliegue del PMV}
\label{fig:despliegue}
\begin{tikzpicture}[
  font=\sffamily\tiny,
  every node/.append style={execute at begin node={\hyphenpenalty=10000\exhyphenpenalty=10000}},
  cont/.style={draw=black!40, fill=white, rounded corners=3pt, minimum width=37mm,
               minimum height=29mm, line width=0.6pt},
  texto/.style={align=center, text width=35mm, anchor=north, inner sep=0pt, text=tinta},
  ext/.style={draw=black!40, dashed, fill=capaexterna, rounded corners=3pt, minimum width=33mm,
              minimum height=15mm, line width=0.5pt},
  vol/.style={cylinder, shape border rotate=90, aspect=0.25, draw=black!45, fill=capadatos,
              minimum width=26mm, minimum height=11mm, align=center, text width=25mm,
              inner sep=1pt, text=tinta, line width=0.5pt},
  doble/.style={{Stealth[length=1.5mm]}-{Stealth[length=1.5mm]}, line width=0.7pt, tinta!75},
  flujo/.style={-{Stealth[length=1.5mm]}, line width=0.7pt, tinta!75},
  monta/.style={line width=0.6pt, dashed, tinta!55},
  rotulo/.style={font=\sffamily\tiny, text=black!65, align=center, inner sep=1.5pt}
]
\def\xA{2.1} \def\xB{7.0} \def\xC{11.9} \def\yS{-5.3} \def\yV{-9.0}
% contenedor{nombre}{x}{y}{título}{líneas}
\newcommand{\contenedor}[5]{%
  \node[cont] (#1) at (#2,#3) {};
  \pic at (#2,#3+1.0) {contenedor};
  \node[texto] at (#2,#3+0.62) {{\bfseries\scriptsize #4}\\[3pt]#5};
}
% externo{nombre}{x}{y}{pictograma}{título}{detalle}
\newcommand{\externo}[6]{%
  \node[ext] (#1) at (#2,#3) {};
  \pic at (#2,#3+0.38) {#4};
  \node[texto, text width=31mm] at (#2,#3+0.02) {{\bfseries #5}\\[1pt]{\color{black!60}#6}};
}

% Exterior
\node[text=tinta, font=\sffamily\tiny\bfseries] (cli) at (\xA+0.3,1.75) {Cliente en Telegram};
\pic at (\xA-1.0,1.75) {telefono};
\externo{tg}{\xA}{0}{avion}{API de bots de Telegram}{HTTPS, sondeo largo}
\pic at (\xB,0.75) {navegador};
\node[align=center, text=tinta, font=\sffamily\tiny\bfseries, anchor=north] (nav) at (\xB,0.38)
  {Navegador web\\[1pt]{\mdseries\color{black!60}cliente y}\\{\mdseries\color{black!60}microemprendedor}};
\externo{llm}{\xC}{0}{nube}{API del modelo multimodal}{Gemini u OpenAI, HTTPS}
\externo{hf}{\xC}{-2.0}{nube}{Hugging Face Hub}{descarga única de E5 y CLIP}

% Servidor
\fill[capaaplicacion!45, rounded corners=6pt, draw=black!40, line width=0.6pt] (0,-3.15) rectangle (14.0,-10.75);
\node[anchor=north west, font=\sffamily\scriptsize\bfseries, text=tinta] at (0.12,-3.2) {Servidor con Docker Engine (docker compose up)};

\contenedor{bot}{\xA}{\yS}{telegram}{imagen vende-pmv:local\\ módulo app.canales.telegram\\ cliente HTTP (httpx), sin modelos\\ se reinicia si falla}
\contenedor{app}{\xB}{\yS}{app}{imagen vende-pmv:local\\ (base python:3.12-slim)\\ migraciones con Alembic\\ uvicorn + FastAPI, puerto 8000\\ E5 y CLIP en CPU (PyTorch)}
\contenedor{db}{\xC}{\yS}{db}{imagen pgvector/pgvector:pg16\\ PostgreSQL 16 + pgvector\\ puerto 5432\\ salud: pg\_isready}

% Volúmenes y secretos, debajo de su contenedor
\node[draw=black!45, fill=white, rounded corners=2pt, minimum width=30mm, minimum height=11mm, line width=0.5pt] (env) at (\xA,\yV) {};
\pic at (\xA-1.0,\yV) {documento};
\node[align=left, text width=21mm, text=tinta] at (\xA+0.35,\yV) {\textbf{.env} (secretos)\\ claves de API y token del bot};
\node[vol] (cache) at (\xB-1.55,\yV) {\textbf{cache\_modelos}\\ /cache/huggingface};
\node[vol] (medios) at (\xB+1.55,\yV) {\textbf{medios}\\ /datos/medios};
\node[vol] (datos) at (\xC,\yV) {\textbf{datos\_db}\\ /var/lib/postgresql/data};

% Comunicación
\draw[doble] (\xA,1.45) -- (tg.north);
\draw[doble] (tg) -- node[rotulo, fill=white] {getUpdates\\ sendMessage} (bot);
\draw[doble] (nav.south) -- node[rotulo, fill=white, pos=0.55] {HTTP, puerto 8000\\ /panel y /chat} (app);
\draw[flujo] (bot) -- node[rotulo, above=2pt] {API de\\ mensajes} (app);
\draw[doble] (app) -- node[rotulo, above=2pt] {SQL y\\ pgvector} (db);
\draw[flujo] ([xshift=13.5mm]app.north) |- node[rotulo, above, pos=0.75] {HTTPS} (llm.west);
\draw[flujo, dashed] ([xshift=16.5mm]app.north) |- node[rotulo, above, pos=0.75] {primer arranque} (hf.west);
% Montajes: líneas verticales hacia cada contenedor
\draw[monta] (env.north) -- (bot.south);
\draw[monta] (cache.north) -- (cache.north |- app.south);
\draw[monta] (medios.north) -- (medios.north |- app.south);
\draw[monta] (datos.north) -- (db.south);
\draw[monta] (env.south) -- ++(0,-0.4) -| (app.south);
\node[font=\sffamily\tiny, text=black!60, anchor=south west, inner sep=0pt] at (0.15,-10.62)
  {Arranque: db sano $\rightarrow$ app sana (GET /salud) $\rightarrow$ telegram. Líneas discontinuas: volúmenes y archivo montados.};
\end{tikzpicture}
\notafig{Los recuadros con línea discontinua son servicios externos. Los volúmenes conservan los datos, las fotografías y los modelos descargados cuando los contenedores se reconstruyen; el archivo de secretos no forma parte del repositorio.}{Elaboración propia.}
\end{figure}

```
<!-- lista: itemize [leftmargin=1.2cm,itemsep=4pt] -->
- **app:** contenedor de la aplicación web, construido sobre la imagen oficial de Python 3.12 en su variante reducida. La imagen instala las dependencias desde el archivo de bloqueo, con PyTorch para procesador, y copia el código, la configuración, las migraciones y los datos de demostración. Al arrancar aplica las migraciones pendientes y luego inicia el servidor uvicorn con FastAPI en el puerto 8000. Los modelos E5 y CLIP se descargan en el primer arranque y se guardan en un volumen, y se precargan en memoria antes de atender al primer cliente, para que la primera consulta no sufra la demora de su carga. Su comprobación de salud consulta la ruta /salud.
- **db:** PostgreSQL 16 con la extensión pgvector, a partir de la imagen publicada por el proyecto pgvector. Almacena el catálogo, las conversaciones, el registro de métricas y las representaciones vectoriales en un volumen persistente.
- **telegram:** el bot, que reutiliza la imagen de la aplicación con otra orden de inicio y se comunica con ella por la red interna. Si no se configuró el testigo del bot, termina sin error y no se reinicia.
<!-- fin de lista -->

El orden de arranque se garantiza con condiciones de salud: la aplicación espera a que la base de datos acepte conexiones, y el bot, a que la aplicación responda. Las claves de la API del proveedor y el testigo del bot se leen de un archivo de variables de entorno excluido del repositorio. La generación de respuestas y el análisis de imágenes se delegan a la API del proveedor del modelo multimodal, que se paga por consumo; el resto del procesamiento, incluidos los modelos de representación, se ejecuta en el servidor.

### Aseguramiento de la calidad {#subsec:calidad}

Cada cambio al código se integra mediante una solicitud de cambios que dispara un flujo de integración continua en GitHub Actions con cuatro etapas: la verificación del estilo y del formato del código con Ruff; las pruebas automatizadas sobre SQLite; la aplicación de todas las migraciones sobre una base PostgreSQL con pgvector, seguida de la comprobación de que el esquema resultante coincide con el modelo declarado en el código; y la repetición de las pruebas sobre esa base, que ejercita el operador de distancia de pgvector. Al cierre del sprint~4, el PMV cuenta con 189 pruebas automatizadas, que cubren el motor, la recuperación, la fusión, la visión, los adaptadores de los proveedores, las cuentas, los canales, el panel y las herramientas de evaluación. Ninguna prueba llama a la API del proveedor ni descarga los modelos de representación, porque usan las implementaciones falsas de las interfaces; así, las pruebas son rápidas, deterministas y no generan costo.

### Desarrollo del PMV con Scrum Solo

El PMV se construyó en seis sprints, numerados del 0 al 5, siguiendo el marco de trabajo descrito en la sección~\ref{sec:metodologia}. La pila del producto se ordenó para contar desde el primer sprint con el registro de métricas, de modo que todas las respuestas del agente, desde la primera, registran los datos que alimentan los indicadores D1.3 y D1.5. La Tabla~\ref{tab:sprints} documenta cada sprint: su objetivo, los elementos de la pila del producto que atendió, el incremento, las pruebas automatizadas al cierre, la evidencia en el repositorio y lo aprendido en la revisión. Los números de la pila corresponden a la pila del producto inicial: (1) estructura y configuración por archivos, (2) registro de métricas, (3) modelo de datos, (4) ingesta del catálogo desde fotos, (5) índice de recuperación de textos e imágenes, (6) motor conversacional con RAG, (7) componente de visión con interruptor, (8) canales de chat web y Telegram, (9) panel sin código, (10) arnés de evaluación y partición del corpus, (11) prueba de carga y (12) cálculo y exportación de resultados. Los elementos (13), derivación al dueño, (14), alta de varios productos a la vez, y (15), fotos de los productos y catálogo web, se agregaron a la pila tras la revisión del PMV desplegado.

El calendario inicial preveía sprints de hasta dos semanas entre octubre y diciembre de 2026. El código avanzó más rápido de lo previsto: los incrementos de los sprints 0 a 4 se integraron en el repositorio el 3 de octubre de 2026, y las semanas siguientes se dedicaron al despliegue en el servidor, a la verificación técnica de la sección~\ref{sec:verificacion} y a la preparación de los instrumentos, mientras se reunían el corpus M2 y las entrevistas a M1. El sprint~5 incorporó la derivación al dueño, surgida de la revisión del PMV desplegado, y comprendió además la prueba de usabilidad, el juicio de expertos y la evaluación ATAM, realizados entre el 1 y el 3 de diciembre de 2026, y la evaluación final y la prueba de carga, del 4 de diciembre, cuyos resultados se presentan en el Capítulo~IV.

```latex
\begingroup
\setstretch{1.0}\footnotesize
\setlength{\tabcolsep}{4pt}
\begin{longtable}{>{\raggedright\arraybackslash}p{2.6cm}
                  >{\raggedright\arraybackslash}p{11.2cm}}
\caption{Documentación de los sprints del desarrollo del PMV}
\label{tab:sprints}\\
\hline
\textbf{Aspecto} & \textbf{Detalle} \\
\hline
\endfirsthead
\caption[]{Documentación de los sprints del desarrollo del PMV (continuación)}\\
\hline
\textbf{Aspecto} & \textbf{Detalle} \\
\hline
\endhead
\hline
\endfoot
\multicolumn{2}{l}{\textbf{Sprint 0. Base técnica y medición}} \\
Objetivo & Contar desde el inicio con la estructura modular, la configuración versionada y el registro de métricas de cada respuesta \\
Pila & 1, 2, 3 (modelo mínimo: negocio, conversación y mensaje) y 8 (chat web) \\
Incremento & Decisión del \textit{stack}; estructura de módulos; configuración en archivos YAML con huella SHA-256; registro de tiempos por etapa, tokens y costo en soles por respuesta; motor con el proveedor Gemini y uno falso para pruebas; chat web; Docker Compose e integración continua \\
Pruebas & 24 \\
Evidencia & Solicitud de cambios n.º~1, integrada el 3 de octubre de 2026 \\
Revisión y aprendizaje & La integración continua aprobó las pruebas en SQLite y en PostgreSQL. En una prueba manual con el modelo real, las respuestas tardaron entre 0.80 y 0.95~s. El registro de métricas funcionó desde la primera respuesta, de modo que ninguna respuesta posterior quedó sin medir \\
\hline
\multicolumn{2}{l}{\textbf{Sprint 1. Catálogo y RAG de texto}} \\
Objetivo & Responder consultas de texto con el catálogo de cada negocio, con precio y stock vigentes \\
Pila & 3 (catálogo multinegocio), 4 (registro manual), 5 (textos con E5), 6 y 9 (panel mínimo) \\
Incremento & Modelo de datos de productos, variantes, fotos, políticas y tono; indexador que solo vuelve a codificar los textos modificados; búsqueda exacta por similitud coseno en pgvector; fichas con precio y stock vigentes; panel mínimo; catálogo ficticio de demostración \\
Pruebas & 62 \\
Evidencia & Solicitud de cambios n.º~2, integrada el 3 de octubre de 2026 \\
Revisión y aprendizaje & Con el catálogo de demostración, el agente usó el stock real, reconoció variantes agotadas y precios propios de variante, y no inventó marcas ausentes. El precio y el stock se leen de la base al responder, no del índice, para que un cambio del dueño se refleje sin reindexar \\
\hline
\multicolumn{2}{l}{\textbf{Sprint 2. Componente multimodal}} \\
Objetivo & Interpretar las fotos de los clientes y registrar productos a partir de una foto \\
Pila & 4 (producto desde una foto), 5 (fotos con CLIP) y 7 \\
Incremento & Análisis estructurado de la foto con el modelo multimodal; codificador CLIP; validación de imágenes; búsqueda por similitud visual; fusión RRF; estrategias \textit{clip}, \textit{descripción} y \textit{fusión}; interruptor del componente; alta de productos desde una fotografía; 38 fotos de catálogo y 9 consultas con imagen de prueba \\
Pruebas & 90 \\
Evidencia & Solicitud de cambios n.º~3, integrada el 3 de octubre de 2026 \\
Revisión y aprendizaje & En las 9 consultas de prueba, \textit{descripción} y \textit{fusión} recuperaron el producto esperado en 9 casos y \textit{clip} en 8, aunque esta última no distingue el color de la foto. Cada consulta con foto hace dos llamadas al modelo, lo que obliga a espaciar las pruebas en el nivel gratuito de la API. Para comparar las rutas por separado, la estrategia \textit{clip} busca solo por la imagen \\
\hline
\multicolumn{2}{l}{\textbf{Sprint 3. PMV funcional completo}} \\
Objetivo & Completar los canales, las cuentas y el panel, y preparar el corpus y el arnés de evaluación \\
Pila & 8 (Telegram), 9 (panel completo) y 10 \\
Incremento & Inicio de sesión y registro en el panel; bot de Telegram y API de mensajes; panel en secciones con stock rápido, búsqueda y diseño para el celular; adaptador para modelos de OpenAI; cargador y validación del corpus; partición 20/80 estratificada; arnés de evaluación con repeticiones y planillas de calificación; rediseño de la interfaz \\
Pruebas & 173 \\
Evidencia & Solicitudes de cambios n.º~5 y n.º~6, integradas el 3 de octubre de 2026 \\
Revisión y aprendizaje & El panel se revisó en una pantalla de 375 × 812 píxeles, la de la prueba de usabilidad. Los archivos CSV del corpus se guardan con fin de línea fijo, porque la conversión automática de Windows alteraba sus huellas SHA-256 \\
\hline
\multicolumn{2}{l}{\textbf{Sprint 4. Instrumentos de medición}} \\
Objetivo & Calcular los indicadores D1.4, D1.5 y D3 a partir de las corridas del arnés \\
Pila & 11 y 12 (cálculo de indicadores) \\
Incremento & Cálculo del acuerdo entre evaluadores (kappa de Cohen) y de D3.1 a D3.3; prueba de carga para D1.4 en tres escenarios; costo por conversación para D1.5; demanda pico; costo de la atención manual \\
Pruebas & 187 (más 2 que se ejecutan a pedido) \\
Evidencia & Solicitud de cambios n.º~7, integrada el 3 de octubre de 2026 \\
Revisión y aprendizaje & El cálculo de kappa se comprobó con un ejemplo publicado y la prueba de carga se ejecutó de punta a punta contra la aplicación. Una prueba que dependía del momento en que se liberaban los objetos de la sesión falló de forma intermitente; desde entonces, los precios se redondean a céntimos también en memoria \\
\hline
\multicolumn{2}{l}{\textbf{Sprint 5. Derivación al dueño, alta en lote, fotos y validación}} \\
Objetivo & Llevar al dueño las conversaciones en las que el cliente decide comprar o necesita a una persona, acortar el registro del catálogo, mostrar los productos con sus fotos y validar el PMV con el grupo de validación y con expertos \\
Pila & 13 (derivación al dueño), 14 (alta de varios productos a la vez) y 15 (fotos de los productos y catálogo web) \\
Incremento & Cuarta versión de las instrucciones, con la marca de derivación; avisos con motivo, resumen y código, a lo más uno pendiente por conversación; enlace al WhatsApp del negocio con el mensaje ya escrito; sección de avisos del panel con la conversación completa; vínculo del Telegram del dueño con un código de un solo uso; interfaz \textit{Notificador}; sexta migración del esquema; alta de hasta 20 productos desde sus fotografías, con análisis en paralelo y una página de revisión conjunta; quinta versión de las instrucciones, con las marcas de fotos y de catálogo; fotos de los productos en el chat web y en Telegram; catálogo web generado e imprimible; séptima migración del esquema \\
Pruebas & 233 (más 2 que se ejecutan a pedido) \\
Evidencia & Commits 51059bc, dfed42f y d4745d0 del repositorio, del 30 de noviembre de 2026 (EV-01, EV-07 y EV-08) \\
Revisión y aprendizaje & El PMV desplegado respondía la preventa, pero cuando el cliente decidía comprar solo le decía que el negocio lo contactaría, sin avisar al dueño ni darle al cliente un medio para hacerlo. Se optó por que el modelo marque la derivación en la misma respuesta, sin otra llamada al proveedor, y por que el texto de contacto salga de una plantilla y no del modelo, para no arriesgar números inventados. El enlace con todo el resumen escrito resultó demasiado largo en el chat, por lo que el mensaje ya escrito lleva solo el código. Con el modelo real, el agente derivaba a veces una pregunta de disponibilidad, ofrecía separar productos y saludaba con un trato marcado por género; tras ajustar las instrucciones, la derivación se marcó con el motivo esperado en 40 de 40 casos (EV-07). Registrar los productos de uno en uno alargaba la carga de un catálogo de 14 a 20 prendas como los de M1, por lo que se agregó el alta en lote. Los clientes piden ver las prendas, y el agente solo podía describirlas, por lo que se agregaron las fotos en las respuestas y el catálogo web; como el modelo a veces repetía una foto ya enviada, esa regla pasó al motor \\
\end{longtable}
\endgroup
\vspace{-6pt}
\notatab{Pila = elementos de la pila del producto, numerados como en el párrafo anterior. Pruebas = pruebas automatizadas que ejecuta la integración continua al cierre del sprint, sobre SQLite y sobre PostgreSQL con pgvector. Las solicitudes de cambios están en el repositorio del proyecto (Anexo~J).}{Elaboración propia.}
```

Entre los sprints~4 y~5, las solicitudes de cambios n.º~11 a n.º~16 agregaron la configuración para ejecutar el PMV en la nube sin instalar Docker en el equipo del autor, el despliegue en el servidor con HTTPS y respaldos diarios, el adaptador de GPT-6 Luna y la búsqueda por imagen a través de la interfaz *Recuperador*. Con ellas, el PMV llegó a 193 pruebas, y con el sprint~5, a las 235 de la Tabla~\ref{tab:pruebas}.

Durante el desarrollo, mientras se reunía el corpus M2, el arnés de evaluación se probó con un conjunto de consultas escritas sobre un catálogo ficticio de demostración. Ese conjunto sirve solo para verificar el funcionamiento de las herramientas y no interviene en la medición de los indicadores, que exige consultas reales, porque los datos generados fuera del comercio real se parecen poco a las conversaciones entre clientes y vendedores (Liu et al., 2023).

El arnés de evaluación, cuyo código está en el Anexo~H junto con el del cálculo de los indicadores y de los costos, ejecuta cada consulta del subconjunto elegido cinco veces, cada una en una conversación nueva, y resume el tiempo y el costo de las respuestas con su media, desviación estándar, mínimo y máximo. Además, exporta una planilla por evaluador para la calificación independiente de las respuestas. La partición del corpus aplica una semilla fija y se registra con la huella de los archivos de entrada y salida, y el arnés impide ejecutar más de una vez el subconjunto de evaluación, de modo que la evaluación final se realiza una sola vez con la versión final del PMV, como exige el protocolo de la sección~\ref{sec:metodologia}. La prueba de carga lanza conversaciones simultáneas en niveles crecientes por la API de mensajes; un nivel se considera atendido cuando todas sus conversaciones reciben todas sus respuestas sin error y en no más de 10~segundos, el criterio de D1.3 (Nielsen, 1993).


```latex
%------------------------------------------------------------------------------
```
## Pruebas técnicas y verificación del PMV {#sec:verificacion}

Esta sección cierra la fase 5 del método (Figura~\ref{fig:metodo}). La verificación comprueba que el PMV se construyó conforme a su especificación, es decir, que cumple los requisitos de la Tabla~\ref{tab:requisitos}; la validación, que comprueba si la plataforma satisface las necesidades de los microemprendimientos frente a los criterios de la sección~\ref{subsec:criterios}, se presenta en el Capítulo~IV. Siguiendo las técnicas de la sección~\ref{sec:metodologia}, la verificación se documentó según la estructura de documentación de pruebas de la norma ISO/IEC/IEEE 29119-3 (ISO, 2021): una matriz de trazabilidad que relaciona cada requisito con sus casos de prueba, el diseño y la ejecución de esos casos, el registro de los defectos y sus correcciones, y las métricas de cobertura y aprobación. Se completó con la verificación de la seguridad y la privacidad, la del despliegue en el servidor, el cálculo de los indicadores de diseño (D1.1, D1.2 y D2.1) y una medición preliminar con los dos modelos candidatos. Las evidencias se identifican con un código (EV-01 a EV-08) y se listan en la nota de la Tabla~\ref{tab:trazabilidad}.

### Matriz de trazabilidad de los requisitos

La Tabla~\ref{tab:trazabilidad} relaciona cada requisito funcional y de calidad con los componentes que lo implementan, los casos de prueba que lo verifican, los archivos de pruebas automatizadas que ejecutan esos casos, la evidencia y el estado.

```latex
\begingroup
\setstretch{1.0}\footnotesize
\setlength{\tabcolsep}{3pt}
\begin{longtable}{>{\raggedright\arraybackslash}p{1.0cm}
                  >{\raggedright\arraybackslash}p{2.5cm}
                  >{\raggedright\arraybackslash}p{1.9cm}
                  >{\raggedright\arraybackslash}p{3.6cm}
                  >{\raggedright\arraybackslash}p{1.7cm}
                  >{\raggedright\arraybackslash}p{2.5cm}}
\caption{Matriz de trazabilidad de los requisitos del PMV}
\label{tab:trazabilidad}\\
\hline
\textbf{Req.} & \textbf{Componente} & \textbf{Casos} & \textbf{Pruebas automatizadas} & \textbf{Evidencia} & \textbf{Estado} \\
\hline
\endfirsthead
\caption[]{Matriz de trazabilidad de los requisitos del PMV (continuación)}\\
\hline
\textbf{Req.} & \textbf{Componente} & \textbf{Casos} & \textbf{Pruebas automatizadas} & \textbf{Evidencia} & \textbf{Estado} \\
\hline
\endhead
\hline
\endfoot
RF01 & Panel y cuentas & CP-01 a CP-03 & test\_cuentas, test\_web & EV-01, EV-04 & Aprobado \\
RF02 & Catálogo y panel & CP-04, CP-05 & test\_catalogo, test\_web, test\_recuperacion & EV-01, EV-04 & Aprobado \\
RF03 & Componente multimodal y panel & CP-06, CP-07, CP-32, CP-33 & test\_vision, test\_web, test\_lote & EV-01, EV-04 & Aprobado \\
RF04 & Panel y catálogo & CP-08 & test\_catalogo, test\_motor & EV-01, EV-04 & Aprobado \\
RF05 & Motor y recuperación & CP-09, CP-10 & test\_motor, test\_recuperacion, test\_contexto & EV-01, EV-03 & Aprobado \\
RF06 & Componente multimodal y recuperación & CP-11 a CP-13 & test\_vision, test\_web, test\_telegram & EV-01 & Aprobado \\
RF07 & Canales & CP-14, CP-15 & test\_web, test\_api, test\_telegram & EV-01, EV-03 & Aprobado \\
RF08 & Métricas y motor & CP-16 & test\_metricas, test\_motor & EV-01 & Aprobado \\
RF09 & Motor, avisos al dueño, panel y canales & CP-27 a CP-31 & test\_avisos & EV-01, EV-07 & Aprobado \\
RF10 & Motor, catálogo y canales & CP-34 a CP-36 & test\_fotos & EV-01, EV-08 & Aprobado \\
RC01 & Métricas & CP-16 & test\_metricas & EV-01 & Aprobado (instrumento) \\
RC02 & Herramientas de evaluación & CP-26 & test\_carga & EV-01 & Aprobado (instrumento) \\
RC03 & Herramientas de evaluación & CP-26 & test\_costos & EV-01 & Aprobado (instrumento) \\
RC04 & Interfaces entre componentes & CP-17 & test\_vision, test\_motor & EV-01, EV-05, EV-06 & Aprobado tras corregir DEF-01 \\
RC05 & Panel & --- & --- & --- & No ejecutado: se valida con usuarios \\
RC06 & Configuración & CP-18, CP-19 & test\_config & EV-01 & Aprobado \\
RC07 & Cuentas, canales y recuperación & CP-20 a CP-25, CP-30 & test\_cuentas, test\_web, test\_recuperacion, test\_motor, test\_telegram, test\_avisos & EV-01, EV-03 & Aprobado \\
\end{longtable}
\endgroup
\vspace{-6pt}
\notatab{Aprobado (instrumento) = se verificó el instrumento que mide el requisito; el cumplimiento del criterio se evalúa en el Capítulo~IV. EV-01 = registro de la ejecución de las pruebas automatizadas (archivo docs/evidencias/EV-01\_pruebas\_automatizadas.txt del repositorio); EV-02 = registros de la integración continua de cada solicitud de cambios; EV-03 = verificación del despliegue (Tabla~\ref{tab:despliegue_verif}); EV-04 = pantallas del PMV (Figuras~\ref{fig:panel} y~\ref{fig:panel_sprint5}); EV-05 = verificación de la independencia de los componentes (Tabla~\ref{tab:acoplamiento}); EV-06 = cambios de código de cada corrección (Tabla~\ref{tab:defectos}); EV-07 = comprobación de la derivación con el modelo real (archivo docs/evidencias/EV-07\_derivacion\_modelo\_real.txt); EV-08 = comprobación de las fotos y del catálogo con el modelo real (archivo docs/evidencias/EV-08\_fotos\_modelo\_real.txt).}{Elaboración propia.}
```

De los diecisiete requisitos, dieciséis tienen al menos un caso de prueba ejecutado. La cobertura de requisitos es $16/17 \times 100 = 94.1$\,%. La brecha corresponde a RC05, la usabilidad percibida, que no puede verificarse con pruebas técnicas porque depende de la opinión de los usuarios; se valida con la prueba de usabilidad del Capítulo~IV. La matriz sirve, además, para calcular la completitud funcional de la arquitectura (D1.1) en la sección~\ref{subsec:indicadores_diseno}.

### Diseño y ejecución de los casos de prueba

Los casos de prueba se diseñaron a partir de los requisitos con tres técnicas: la partición de equivalencia, que separa entradas válidas e inválidas; el análisis de valores límite, aplicado a los tamaños de archivo, la vigencia de la sesión y los rangos de los parámetros; y las pruebas de acceso no autorizado, dirigidas al aislamiento entre negocios. La Tabla~\ref{tab:casos} presenta los 36 casos, con la entrada, el resultado esperado y la prueba automatizada que los ejecuta; el Anexo~C incluye la plantilla de caso de prueba con un caso completo como ejemplo.

```latex
\begingroup
\setstretch{1.0}\footnotesize
\setlength{\tabcolsep}{3pt}
\begin{longtable}{>{\raggedright\arraybackslash}p{1.05cm}
                  >{\raggedright\arraybackslash}p{1.05cm}
                  >{\raggedright\arraybackslash}p{1.35cm}
                  >{\raggedright\arraybackslash}p{4.8cm}
                  >{\raggedright\arraybackslash}p{3.4cm}
                  >{\raggedright\arraybackslash}p{1.55cm}}
\caption{Casos de prueba de verificación del PMV}
\label{tab:casos}\\
\hline
\textbf{Caso} & \textbf{Req.} & \textbf{Tipo} & \textbf{Entrada y resultado esperado} & \textbf{Prueba automatizada} & \textbf{Estado} \\
\hline
\endfirsthead
\caption[]{Casos de prueba de verificación del PMV (continuación)}\\
\hline
\textbf{Caso} & \textbf{Req.} & \textbf{Tipo} & \textbf{Entrada y resultado esperado} & \textbf{Prueba automatizada} & \textbf{Estado} \\
\hline
\endhead
\hline
\endfoot
CP-01 & RF01 & Normal & Registro con nombre, usuario y contraseña válidos: se crean el negocio, la cuenta y la sesión & \nolinkurl{test_registro_crea_negocio_y_cuenta} & Aprobado \\
CP-02 & RF01 & Error & Contraseña de menos de ocho caracteres, confirmación distinta o usuario repetido: el registro se rechaza con un mensaje & \nolinkurl{test_registro_valida_credenciales}, \nolinkurl{test_usuario_repetido} & Aprobado \\
CP-03 & RF01 & Límite & Sesión iniciada hace más de siete días: se pide ingresar de nuevo & \nolinkurl{test_sesion_vencida} & Aprobado \\
CP-04 & RF02 & Normal & Alta, edición y eliminación de un producto con variantes: el índice se actualiza y el producto eliminado deja de recuperarse & \nolinkurl{test_al_editar_se_reindexa_y_al_eliminar_se_quita} & Aprobado \\
CP-05 & RF02 & Error & Precio no numérico o negativo, o archivo que no es una imagen: se rechaza con un aviso & \nolinkurl{test_leer_precio_invalido}, \nolinkurl{test_panel_rechaza_archivo_que_no_es_imagen} & Aprobado \\
CP-06 & RF03 & Normal & Foto de un producto: la plataforma propone nombre, categoría, colores y características para revisar & \nolinkurl{test_panel_producto_desde_foto}, \nolinkurl{test_analizador_interpreta_la_respuesta} & Aprobado \\
CP-07 & RF03 & Error & Respuesta del modelo con JSON inválido o foto pendiente alterada en el formulario: se rechaza sin guardar datos & \nolinkurl{test_analizador_rechaza_json_invalido}, \nolinkurl{test_panel_rechaza_foto_pendiente_manipulada} & Aprobado \\
CP-08 & RF04 & Normal & Crear, editar y borrar políticas; negocio sin tono configurado: el agente usa el tono por defecto & \nolinkurl{test_politica_crear_actualizar_y_borrar}, \nolinkurl{test_tono_por_defecto_si_el_negocio_no_configuro} & Aprobado \\
CP-09 & RF05 & Normal & Consulta por un producto: el modelo recibe la ficha con el precio y el stock leídos de la base al responder & \nolinkurl{test_entrega_al_modelo_productos_recuperados_con_datos_vigentes} & Aprobado \\
CP-10 & RF05 & Error & El proveedor del modelo falla: la falla queda registrada y el cliente recibe un aviso & \nolinkurl{test_falla_del_proveedor_queda_registrada} & Aprobado \\
CP-11 & RF06 & Normal & Consulta con foto en la estrategia de fusión: se combinan la ruta visual y la textual & \nolinkurl{test_consulta_con_foto_en_modo_fusion} & Aprobado \\
CP-12 & RF06 & Límite & Componente de visión desactivado, o foto de Telegram mayor que el límite de 5~MB: la foto se ignora o no se descarga & \nolinkurl{test_interruptor_apagado_ignora_la_foto}, \nolinkurl{test_foto_muy_pesada_no_se_descarga} & Aprobado \\
CP-13 & RF06 & Error & Archivo con extensión de imagen pero contenido inválido: se avisa al cliente sin llamar al modelo & \nolinkurl{test_foto_invalida}, \nolinkurl{test_foto_invalida_avisa_al_cliente} & Aprobado \\
CP-14 & RF07 & Normal & Mensajes sucesivos por Telegram y por la API: continúan la misma conversación; \textit{/start} inicia una nueva & \nolinkurl{test_responde_texto_y_mantiene_la_conversacion}, \nolinkurl{test_mensaje_y_continuidad_por_conversacion_id} & Aprobado \\
CP-15 & RF07 & Error & Mensaje vacío o sin texto ni foto: se rechaza (HTTP 422) & \nolinkurl{test_rechaza_mensaje_vacio}, \nolinkurl{test_chat_sin_texto_ni_foto} & Aprobado \\
CP-16 & RF08, RC01 & Normal & Una respuesta del agente: se registran los tiempos por etapa, los tokens, el costo y la huella de la configuración & \nolinkurl{test_responde_y_registra_metricas}, \nolinkurl{test_cronometro_mide_total_y_etapas} & Aprobado \\
CP-17 & RC04 & Normal & Búsqueda por imagen con otro recuperador que cumple la interfaz: el motor funciona sin cambios & \nolinkurl{test_motor_busca_por_imagen_a_traves_de_la_interfaz} & Aprobado \\
CP-18 & RC06 & Normal & Cambio de las instrucciones o del interruptor de visión: la huella cambia; sin cambios, se mantiene & \nolinkurl{test_huella_cambia_si_cambia_el_prompt}, \nolinkurl{test_huella_estable_si_no_cambia_nada} & Aprobado \\
CP-19 & RC06 & Límite & Temperatura fuera de rango o modelo sin precio registrado: la aplicación no arranca & \nolinkurl{test_rechaza_temperatura_fuera_de_rango}, \nolinkurl{test_falla_si_el_modelo_no_tiene_precio} & Aprobado \\
CP-20 & RC07 & No autorizado & El usuario del negocio A abre el panel del negocio B: acceso denegado & \nolinkurl{test_no_entra_al_negocio_de_otro} & Aprobado \\
CP-21 & RC07 & No autorizado & El usuario del negocio A envía un cambio de stock de un producto de B: el stock de B no cambia & \nolinkurl{test_panel_stock_de_otro_negocio_no_cambia} & Aprobado \\
CP-22 & RC07 & No autorizado & Formulario enviado sin el testigo CSRF: se rechaza & \nolinkurl{test_post_sin_token_csrf_es_rechazado} & Aprobado \\
CP-23 & RC07 & No autorizado & Rutas del panel sin sesión: redirigen al ingreso & \nolinkurl{test_panel_sin_sesion_redirige_al_ingreso} & Aprobado \\
CP-24 & RC07 & Normal & Consulta en un negocio: no recupera productos ni conversaciones de otro negocio & \nolinkurl{test_no_mezcla_catalogos_de_negocios}, \nolinkurl{test_conversacion_de_otro_negocio_no_se_reutiliza} & Aprobado \\
CP-25 & RC07 & Normal & Chat de Telegram: se identifica con un seudónimo HMAC estable y el token del bot no aparece en los errores & \nolinkurl{test_ref_chat_es_estable_y_depende_de_la_clave}, \nolinkurl{test_errores_de_telegram_no_exponen_el_token} & Aprobado \\
CP-26 & RC02, RC03 & Normal & Escenario de carga y costo por conversación con datos conocidos: la capacidad, la demanda pico y el costo coinciden con el cálculo manual & \nolinkurl{test_escenario_sube_de_nivel_y_mide_capacidad}, \nolinkurl{test_costo_por_conversacion_con_infraestructura} & Aprobado \\
CP-27 & RF09 & Normal & El cliente decide comprar y el negocio registró su WhatsApp: se crea un aviso con código y resumen, el cliente recibe el enlace al WhatsApp sin la marca de derivación y el dueño recibe el aviso con el enlace a la conversación & \nolinkurl{test_intencion_de_compra_crea_aviso_y_da_el_whatsapp}, \nolinkurl{test_panel_lista_avisos_y_marca_atendido} & Aprobado \\
CP-28 & RF09 & Límite & Varias derivaciones en una conversación y marca cortada por el límite de tokens: un solo aviso pendiente, que se actualiza y vuelve a notificar solo si una consulta pasa a compra; la marca incompleta no llega al cliente & \nolinkurl{test_un_aviso_pendiente_por_conversacion}, \nolinkurl{test_quita_una_marca_cortada_por_el_limite_de_tokens} & Aprobado \\
CP-29 & RF09 & Error & Falla del envío al Telegram del dueño, dueño sin canal vinculado o negocio sin WhatsApp: el cliente recibe su respuesta, el aviso queda en el panel con el motivo y el agente pide el número del cliente & \nolinkurl{test_una_falla_de_envio_no_afecta_la_respuesta}, \nolinkurl{test_sin_whatsapp_pide_el_contacto_al_cliente} & Aprobado \\
CP-30 & RF09, RC07 & No autorizado & Código de vínculo reutilizado, vencido o inválido, y acceso a los avisos o conversaciones de otro negocio: se rechazan & \nolinkurl{test_vinculo_de_un_solo_uso}, \nolinkurl{test_vinculo_vencido}, \nolinkurl{test_panel_no_muestra_avisos_ni_chats_de_otro_negocio} & Aprobado \\
CP-31 & RF09 & Normal & Conversaciones de la evaluación y de la prueba de carga que derivan: el aviso se registra sin enviarse al dueño & \nolinkurl{test_evaluacion_y_carga_registran_sin_enviar} & Aprobado \\
CP-32 & RF03 & Normal & Tres fotografías subidas a la vez: quedan tres propuestas para revisar; se guardan las que tienen precio, con una variante por talla y color y su foto, y la que no lo tiene sigue pendiente con lo ya escrito & \nolinkurl{test_varias_fotos_quedan_para_revisar}, \nolinkurl{test_guarda_los_que_tienen_precio_y_deja_los_demas} & Aprobado \\
CP-33 & RF03 & Límite & Más de 20 fotografías, un archivo que no es imagen, un precio inválido o una falla del análisis: se rechaza el lote, se descarta el archivo, se conserva lo escrito o se pide completar a mano & \nolinkurl{test_limites_del_lote}, \nolinkurl{test_precio_invalido_se_muestra_sin_perder_datos}, \nolinkurl{test_si_falla_el_analisis_se_completa_a_mano} & Aprobado \\
CP-34 & RF10 & Normal & El agente presenta dos productos con foto: el cliente recibe la respuesta sin la marca y, en el chat web, una tarjeta por producto con su foto, nombre, precio y enlace al catálogo; en Telegram, un álbum después del texto; en el turno siguiente, el modelo ve las fotos ya enviadas & \nolinkurl{test_adjunta_fotos_de_productos_recuperados}, \nolinkurl{test_chat_web_y_api_muestran_las_fotos}, \nolinkurl{test_telegram_envia_las_fotos_despues_del_texto} & Aprobado \\
CP-35 & RF10 & Límite & Código inventado, de otro negocio o de un producto sin foto, más fotos que el límite, foto ya enviada, fotos desactivadas o falla del envío a Telegram: la foto se descarta y el cliente conserva el texto & \nolinkurl{test_producto_de_otro_negocio_no_se_muestra}, \nolinkurl{test_limite_y_fotos_apagadas}, \nolinkurl{test_extrae_fotos_y_catalogo} & Aprobado \\
CP-36 & RF10 & Normal & El cliente pide el catálogo: la respuesta termina con el enlace al catálogo web, antes del mensaje de derivación; la página agrupa los productos por categoría con precio, tallas y colores con stock, marca los agotados, muestra las políticas y ofrece pedir por WhatsApp si el negocio lo registró & \nolinkurl{test_catalogo_agrega_el_enlace}, \nolinkurl{test_catalogo_web}, \nolinkurl{test_panel_enlaza_el_catalogo_y_muestra_las_fotos_enviadas} & Aprobado \\
\end{longtable}
\endgroup
\vspace{-6pt}
\notatab{Tipo: Normal = entrada válida; Límite = valores en el borde de lo admitido; Error = entrada inválida o falla de un servicio externo; No autorizado = intento de acceso a datos o funciones sin permiso. Ejecución del 30 de noviembre de 2026 por el investigador, sobre el commit dfed42f del repositorio (EV-01).}{Elaboración propia.}
```

Los 36 casos se ejecutaron y se aprobaron, de modo que la tasa de aprobación es $36/36 \times 100 = 100$\,%. Este resultado no prueba la ausencia de defectos: indica que el PMV se comporta como se especificó en las situaciones probadas, incluidas las de error y de acceso no autorizado.

### Pruebas automatizadas e integración continua

Los casos de prueba forman parte de una batería de 235 pruebas automatizadas, que la Tabla~\ref{tab:pruebas} agrupa por el componente que verifican. La tasa de aprobación de la batería fue de $233/233 \times 100 = 100$\,% de las pruebas ejecutadas. Todas usan las implementaciones falsas del proveedor de modelos y de los codificadores, de modo que se ejecutan sin red, sin costo y con resultados deterministas; solo dos pruebas, que comparan las representaciones de E5 real, se ejecutan a pedido porque descargan el modelo.

```latex
\begin{table}[!htbp]
\centering
\caption{Pruebas automatizadas del PMV por componente}
\label{tab:pruebas}
\setstretch{1.0}\footnotesize
\setlength{\tabcolsep}{4pt}
\begin{tabular}{>{\raggedright\arraybackslash}p{2.9cm} >{\raggedright\arraybackslash}p{5.9cm} cccc}
\hline
\textbf{Componente} & \textbf{Qué se verifica} & \textbf{Pruebas} & \textbf{Ejec.} & \textbf{Aprob.} & \textbf{Fall.} \\
\hline
Motor conversacional & Respuesta con historial, datos vigentes de precio y stock, registro de métricas, fallas del proveedor e instrucciones del sistema & 13 & 13 & 13 & 0 \\
Recuperación & Búsqueda por similitud coseno, índice por negocio y por modelo, y representaciones de E5 & 10 & 8 & 8 & 0 \\
Componente multimodal & Validación de imágenes, análisis estructurado, estrategias, fusión RRF, interruptor de visión y búsqueda por imagen a través de la interfaz & 20 & 20 & 20 & 0 \\
Proveedores de modelos & Peticiones a las API de Gemini y OpenAI, esquema JSON estricto, razonamiento y temperatura & 14 & 14 & 14 & 0 \\
Catálogo e indexación & Alta, edición y eliminación de productos, variantes, fotos y políticas, con la actualización del índice & 14 & 14 & 14 & 0 \\
Panel y chat web & Rutas del panel, alta desde una o varias fotos, stock, configuración del negocio y chat del cliente & 36 & 36 & 36 & 0 \\
Cuentas y seguridad & Registro, inicio de sesión, scrypt, sesiones, CSRF y aislamiento entre negocios & 21 & 21 & 21 & 0 \\
Canales externos & API de mensajes y bot de Telegram con seudónimo HMAC & 17 & 17 & 17 & 0 \\
Avisos al dueño & Marca de derivación, avisos, enlace al WhatsApp, envío al dueño, vínculo de Telegram y sección de avisos del panel & 22 & 22 & 22 & 0 \\
Fotos y catálogo web & Marcas de fotos y de catálogo, fotos en el chat web y en Telegram, catálogo web y enlaces del panel & 12 & 12 & 12 & 0 \\
Métricas y configuración & Cronómetro por etapa, costo por respuesta, huella de la configuración y validación de parámetros & 14 & 14 & 14 & 0 \\
Herramientas de evaluación & Corpus y partición, arnés con repeticiones, indicadores D3, prueba de carga y costo por conversación & 42 & 42 & 42 & 0 \\
\hline
\textbf{Total} & & \textbf{235} & \textbf{233} & \textbf{233} & \textbf{0} \\
\hline
\end{tabular}
\notatab{Ejec. = ejecutadas; Aprob. = aprobadas; Fall. = fallidas. Las 2 pruebas no ejecutadas usan el modelo E5 real y se ejecutan a pedido porque lo descargan. Ejecución del 30 de noviembre de 2026 sobre el commit dfed42f (EV-01); la integración continua obtuvo los mismos resultados sobre SQLite y PostgreSQL con pgvector (EV-02).}{Elaboración propia.}
\end{table}
```

Hasta el 25 de octubre de 2026 se incorporaron al repositorio catorce solicitudes de cambio, y cada una superó antes las cuatro etapas de la integración continua descrita en la sección~\ref{subsec:calidad}: verificación del estilo, pruebas sobre SQLite, aplicación y comprobación de las migraciones sobre PostgreSQL con pgvector, y repetición de las pruebas sobre esa base.

### Registro de defectos y correcciones

Durante el desarrollo y la verificación se registraron seis defectos. La Tabla~\ref{tab:defectos} presenta, para cada uno, el requisito afectado, su severidad, la causa raíz, la corrección y la prueba de regresión que la confirma. Se distingue entre los defectos del sistema y las limitaciones del entorno, como recomienda la documentación de pruebas (ISO, 2021).

```latex
\begingroup
\setstretch{1.0}\footnotesize
\setlength{\tabcolsep}{3pt}
\begin{longtable}{>{\raggedright\arraybackslash}p{1.3cm}
                  >{\raggedright\arraybackslash}p{3.0cm}
                  >{\raggedright\arraybackslash}p{1.7cm}
                  >{\raggedright\arraybackslash}p{3.0cm}
                  >{\raggedright\arraybackslash}p{2.9cm}
                  >{\raggedright\arraybackslash}p{1.35cm}}
\caption{Registro de defectos del PMV}
\label{tab:defectos}\\
\hline
\textbf{Defecto} & \textbf{Descripción y requisito} & \textbf{Severidad} & \textbf{Causa raíz y corrección} & \textbf{Regresión} & \textbf{Estado} \\
\hline
\endfirsthead
\caption[]{Registro de defectos del PMV (continuación)}\\
\hline
\textbf{Defecto} & \textbf{Descripción y requisito} & \textbf{Severidad} & \textbf{Causa raíz y corrección} & \textbf{Regresión} & \textbf{Estado} \\
\hline
\endhead
\hline
\endfoot
DEF-01 & El motor invocaba directamente la búsqueda por imagen de la base vectorial (RC04) & Media & La búsqueda por imagen no formaba parte de la interfaz del recuperador; se agregó a la interfaz (commit 0374f1e, 25 de octubre de 2026) & CP-17 y batería completa & Cerrado \\
DEF-02 & En la estrategia \textit{clip}, el texto genérico del cliente se fusionaba con la ruta visual, de modo que la estrategia no medía solo la imagen (RF06, D3.3) & Media & La estrategia usaba siempre las dos rutas; ahora cada estrategia usa una ruta o su combinación (commit a6f4565, 4 de octubre) & \nolinkurl{test_estrategia_clip_busca_solo_por_imagen} & Cerrado \\
DEF-03 & La conversión automática del fin de línea en Windows cambiaba la huella SHA-256 de los archivos del corpus (RC06) & Media & El control de versiones convertía el fin de línea; los archivos del corpus se fijaron con fin de línea LF (commit d84823d) & \nolinkurl{test_escribir_y_leer_conserva_el_corpus} & Cerrado \\
DEF-04 & Una prueba fallaba de forma intermitente al comparar precios (RF08) & Baja & El valor dependía del momento en que se liberaban los objetos de la sesión; los precios se redondean a céntimos también en memoria (sprint~4) & Batería completa, repetida & Cerrado \\
DEF-05 & La creación del entorno de desarrollo en la nube fallaba (limitación del entorno, no del PMV) & Baja & La imagen base incluía un repositorio de paquetes sin firma; se quitó de la configuración (commits f07bb30 y 4ed1e43) & Creación del entorno & Cerrado \\
DEF-06 & Ante «sandalias doradas en 36», el agente informó que la talla estaba agotada sin ofrecer la 36 plateada disponible (RF05) & Media & Decisión del modelo de lenguaje: las instrucciones ya piden ofrecer las variantes disponibles. Se acepta como defecto pendiente y se mide con la calificación de D3.1 & Evaluación con el corpus (Capítulo~IV) & Abierto \\
\end{longtable}
\endgroup
\vspace{-6pt}
\notatab{Severidad: Alta = impide usar una función o expone datos; Media = produce un resultado incorrecto o invalida una medición; Baja = no afecta el resultado para el usuario. Los cambios de código de cada corrección están en el repositorio (EV-06).}{Elaboración propia.}
```

De los seis defectos, cinco están cerrados y uno sigue abierto; ninguno es de severidad alta, cuatro son de severidad media y dos, de severidad baja, y ninguno se reabrió. El defecto abierto, DEF-06, no es un error del código sino del modelo de lenguaje: no puede corregirse con una prueba determinista, por lo que queda registrado y se mide con la calificación de las respuestas.

### Seguridad, privacidad y aspectos éticos

La seguridad del PMV se verificó con las categorías de la guía de pruebas de seguridad web de OWASP (OWASP Foundation, 2020) que corresponden a sus funciones, como resume la Tabla~\ref{tab:seguridad}.

```latex
\begin{table}[!htbp]
\centering
\caption{Verificación de la seguridad del PMV}
\label{tab:seguridad}
\setstretch{1.0}\small\setlength{\tabcolsep}{4pt}
\begin{tabular}{>{\raggedright\arraybackslash}p{3.2cm} >{\raggedright\arraybackslash}p{6.3cm} >{\raggedright\arraybackslash}p{3.8cm}}
\hline
\textbf{Categoría} & \textbf{Control implementado} & \textbf{Verificación} \\
\hline
Autenticación & Contraseña de al menos ocho caracteres guardada como derivación scrypt con sal (Percival y Josefsson, 2016) & CP-01, CP-02 \\
Gestión de sesiones & Testigo aleatorio guardado como resumen SHA-256, vencimiento a los siete días y cierre de sesión; código de vínculo del Telegram del dueño de un solo uso, con vencimiento a los 30 minutos & CP-03, CP-23, CP-30 \\
Autorización & Cada consulta del panel y del agente se filtra por el negocio de la sesión & CP-20, CP-21, CP-24, CP-30 \\
Falsificación de peticiones & Testigo CSRF en todos los formularios del panel & CP-22 \\
Validación de entradas & Tipo de imagen por su firma, tamaño máximo de 5~MB y mensajes no vacíos & CP-05, CP-12, CP-13, CP-15 \\
Manejo de errores & Las fallas se registran sin exponer secretos; el cliente recibe un aviso & CP-10, CP-25 \\
Configuración del servidor & HTTPS, puertos cerrados salvo web y SSH, ingreso solo con llave & Tabla~\ref{tab:despliegue_verif} \\
Secretos & Claves en un archivo de entorno excluido del repositorio; revisión del historial sin claves ni datos personales & Revisión del 28 de noviembre de 2026 \\
\hline
\end{tabular}
\notatab{CP = caso de prueba de la Tabla~\ref{tab:casos}. Las versiones de las dependencias están fijadas en el archivo de bloqueo del repositorio.}{Elaboración propia, con las categorías de OWASP Foundation (2020).}
\end{table}
```

En cuanto a la privacidad, la plataforma aplica la minimización: el agente guarda el texto de los mensajes y las métricas de cada respuesta, y las fotos de los clientes solo se conservan si la configuración lo permite. Se distinguieron dos tratamientos que no son equivalentes. El corpus M2 se *anonimizó*: los nombres, teléfonos, direcciones y usuarios se reemplazaron por marcas antes del análisis y no pueden reconstruirse. Los chats de Telegram, en cambio, se *seudonimizan*: la conversación se identifica con un código HMAC del identificador del chat (Ecuación~\ref{eq:hmac}), que permite continuar la conversación sin guardar la identidad del cliente, pero que podría vincularse con ella si se conociera la clave. La derivación al dueño no cambia este tratamiento: el agente entrega al cliente el WhatsApp del negocio en lugar de pedirle sus datos, y solo si el negocio no registró un número le ofrece dejar el suyo, de forma voluntaria. El único identificador de Telegram que se guarda es el del dueño, que lo registra por su propia acción para recibir los avisos. Los datos de campo se guardan fuera del repositorio y se eliminan al cerrar el estudio, conforme a la Ley N.º~29733 (Congreso de la República del Perú, 2011).

En lo ético, los participantes de M1 dieron su consentimiento informado antes de la entrevista y de compartir sus historiales (Anexo~A), y cada participante de la prueba de usabilidad y del juicio de expertos aceptó participar antes de su sesión; los expertos lo hicieron por mensaje de WhatsApp. Los resultados se informan completos: el defecto abierto y los requisitos no verificados se registran como tales, y las limitaciones del corpus, como la escasez de consultas con imagen, se exponen en la sección~\ref{subsec:caracterizacion}.

### Verificación del despliegue

El PMV se desplegó en el servidor descrito en la sección~3.5.2, un servidor virtual con 6 núcleos, 12~GB de memoria y Ubuntu~24.04, con un costo de US\$~9.00 mensuales. La Tabla~\ref{tab:despliegue_verif} resume las verificaciones realizadas sobre el despliegue.

```latex
\begin{table}[!htbp]
\centering
\caption{Verificación del despliegue del PMV}
\label{tab:despliegue_verif}
\begin{tabular}{>{\raggedright\arraybackslash}p{3.1cm} >{\raggedright\arraybackslash}p{4.6cm} >{\raggedright\arraybackslash}p{5.1cm}}
\hline
\textbf{Verificación} & \textbf{Procedimiento} & \textbf{Resultado} \\
\hline
Disponibilidad & Estado de los contenedores y ruta /salud & Aplicación y base de datos sanas; /salud responde \\
Conexión cifrada & Certificado del dominio y acceso por HTTP & Certificado de Let's Encrypt con renovación automática; HTTP redirige a HTTPS \\
Exposición de servicios & Conexión desde internet a los puertos de la base de datos y de la aplicación & Rechazadas: solo responden HTTP, HTTPS y SSH \\
Acceso al servidor & Intento de ingreso por contraseña & Rechazado: solo se ingresa con llave SSH \\
Respaldo & Ejecución del respaldo programado & Volcado de las 12 tablas; respaldo diario a las 03:30 \\
Recursos & Memoria por contenedor durante la medición preliminar & Aplicación 2.1~GB, base de datos 43~MB, bot 23~MB, proxy 14~MB; 2.5 de 11.7~GB en uso \\
Funcionamiento extremo a extremo & Consulta por la API pública y por Telegram & Respuesta con precio y stock correctos; bot atendiendo \\
\hline
\end{tabular}
\notatab{Verificaciones realizadas el 25 de octubre de 2026.}{Elaboración propia.}
\end{table}

```
### Indicadores de diseño {#subsec:indicadores_diseno}

D1.1, D1.2 y D2.1 se calculan sobre el diseño y el PMV, sin el corpus ni los participantes.

```latex
\textbf{Completitud funcional de la arquitectura (D1.1).} Según la matriz de trazabilidad de la Tabla~\ref{tab:trazabilidad}, los diez requisitos funcionales de la Tabla~\ref{tab:requisitos} están asignados a al menos un componente de la arquitectura. Con $A = 0$ y $B = 10$, D1.1 $= (1 - 0/10) \times 100 = 100$\,\%. Las entrevistas a M1 no agregaron requisitos funcionales: la regla de precio por mayor que describieron los dueños se registra como una política del negocio (RF04).

\textbf{Acoplamiento de componentes (D1.2).} Según el requisito RC04 y la Figura~\ref{fig:clases}, seis componentes se especificaron como independientes: el proveedor de modelos, el codificador de textos, el codificador de imágenes, el analizador de imágenes, el recuperador y los canales. En cada uno se revisaron las dependencias del código, para comprobar que el resto de la aplicación lo usa solo a través de su interfaz, y se verificó que puede sustituirse por las implementaciones alternativas o falsas de las pruebas automatizadas sin modificar a los demás. La primera medición encontró que el motor invocaba directamente la búsqueda por imagen de la base vectorial, de modo que cambiar el almacenamiento de vectores habría exigido modificar el motor: $A = 5$ y D1.2 $= 83.3$\,\%. Siguiendo el ciclo de construcción y evaluación del método (sección~\ref{sec:metodologia}), la búsqueda por imagen se incorporó a la interfaz del recuperador y una prueba automatizada verifica que el motor funciona con otro recuperador que cumple la misma interfaz. En la segunda medición $A = 6$ y D1.2 $= 100$\,\%. La derivación al dueño del sprint~5 agregó un séptimo componente independiente, el canal de avisos, declarado con la interfaz \textit{Notificador}: el motor registra los avisos sin conocer el medio de envío, y las pruebas lo sustituyen por una implementación falsa. Con $A = 7$ y $B = 7$, D1.2 se mantiene en 100\,\%. La Tabla~\ref{tab:acoplamiento} detalla la verificación.

\begin{table}[!htbp]
\centering
\caption{Verificación de la independencia de los componentes (D1.2)}
\label{tab:acoplamiento}
\begin{tabular}{>{\raggedright\arraybackslash}p{3.0cm} >{\raggedright\arraybackslash}p{4.6cm} >{\raggedright\arraybackslash}p{5.2cm}}
\hline
\textbf{Componente} & \textbf{Implementaciones} & \textbf{Evidencia de sustitución} \\
\hline
Proveedor de modelos & Gemini, OpenAI y falsa & Cambio de proveedor solo en la configuración, ejercido en el servidor con Gemini y GPT-6 Luna (Tabla~\ref{tab:preliminar}); motor y visión probados con la implementación falsa \\
Codificador de textos & multilingual-E5 y falsa & Recuperación e indexación probadas con la implementación falsa \\
Codificador de imágenes & CLIP y falsa & Visión e indexación probadas con la implementación falsa \\
Analizador de imágenes & Modelo multimodal del proveedor configurado & Recibe el proveedor por su interfaz; componente multimodal probado con la implementación falsa \\
Recuperador & Búsqueda vectorial en PostgreSQL & Tras el ajuste, el motor funciona con otro recuperador que cumple la interfaz \\
Canales & Chat web, API de mensajes y Telegram & El bot usa solo la API de mensajes; ningún canal depende de otro \\
Canal de avisos & Telegram, nulo (solo panel) y falsa & El motor y el panel funcionan con las tres implementaciones; los avisos se probaron con la falsa \\
\hline
\end{tabular}
\notatab{Implementación falsa: implementación determinista, sin red ni modelos, usada por las pruebas automatizadas.}{Elaboración propia.}
\end{table}

\textbf{Completitud funcional del módulo de personalización (D2.1).} Los cuatro parámetros requeridos por la definición del indicador, es decir, el catálogo, los precios, las políticas de envío y el tono de comunicación, se configuran desde el panel sin escribir código (Tabla~\ref{tab:configuracion} y Figura~\ref{fig:panel}): $A = 0$, $B = 4$ y D2.1 $= 100$\,\%. El panel permite configurar además las existencias y las políticas de horario, pagos y cambios.

```
### Medición preliminar del tiempo de respuesta y del costo

Para verificar el arnés de evaluación y el registro de métricas sobre el despliegue, se ejecutó el subconjunto de desarrollo del corpus sintético de demostración, formado por diez consultas escritas sobre el catálogo ficticio, dos de ellas con imagen, con tres repeticiones cada una. Se ejecutó con los dos modelos candidatos, Gemini 3.5 Flash-Lite y GPT-6 Luna, ambos en el nivel de pago de sus API, con la estrategia de fusión y la visión activada. Para pasar de un modelo al otro solo se cambió la configuración, lo que confirma en el sistema desplegado la independencia del proveedor de modelos (D1.2). La Tabla~\ref{tab:preliminar} resume los resultados.

```latex
\begin{table}[!htbp]
\centering
\caption{Medición preliminar con los modelos candidatos}
\label{tab:preliminar}
\begin{tabular}{>{\raggedright\arraybackslash}p{6.4cm} >{\centering\arraybackslash}p{3.0cm} >{\centering\arraybackslash}p{3.0cm}}
\hline
\textbf{Medida} & \textbf{Gemini 3.5 Flash-Lite} & \textbf{GPT-6 Luna} \\
\hline
Respuestas sin error & 30 de 30 & 30 de 30 \\
Producto esperado entre los recuperados & 100\,\% & 100\,\% \\
Tiempo medio de respuesta & 1.45~s & 2.15~s \\
Tiempo medio en consultas de texto (máximo) & 1.15~s (3.06~s) & 1.77~s (2.57~s) \\
Tiempo medio en consultas con imagen (máximo) & 2.66~s (4.69~s) & 3.63~s (4.52~s) \\
Tiempo medio de generación & 0.77~s & 1.53~s \\
Tiempo medio del análisis de la imagen & 1.62~s & 1.97~s \\
Tokens por respuesta (entrada / salida) & 1\,291 / 100 & 1\,248 / 62 \\
Costo por respuesta & S/~0.0022 & S/~0.00054 \\
\hline
\end{tabular}
\notatab{Subconjunto de desarrollo del corpus sintético (10 consultas, 2 con imagen), 3 repeticiones por consulta, ejecutado en el servidor del PMV el 25 de octubre de 2026. GPT-6 Luna con el razonamiento desactivado (0 tokens de razonamiento). Costo con los precios del nivel de pago por millón de tokens de entrada y de salida: US\$~0.30 y 2.50 para Gemini 3.5 Flash-Lite (Google, 2026) y US\$~0.10 y 0.50 para GPT-6 Luna (OpenAI, 2026), y un tipo de cambio de S/~3.442 por dólar. El tiempo de las consultas con imagen incluye el análisis de la imagen.}{Elaboración propia.}
\end{table}
```

Gemini 3.5 Flash-Lite respondió en menos tiempo, sobre todo en la generación, mientras que GPT-6 Luna costó cerca de la cuarta parte por respuesta, en parte porque produjo respuestas más breves. En los dos casos, el tiempo máximo quedó por debajo de 5~s, lejos del criterio de 10 segundos de D1.3.

Estos valores no son la medición de D1.3 ni de D1.5, ni deciden la selección del modelo, porque provienen de consultas de demostración y no del corpus M2. Además, recuperar el producto esperado no garantiza que la respuesta sea correcta; eso lo determina la calificación de los evaluadores. La selección se hizo con el subconjunto de desarrollo del corpus M2, según la sección~\ref{sec:metodologia}, y su resultado se presenta en el Capítulo~IV (Tabla~\ref{tab:seleccion}).


```latex
%==============================================================================
%  CAPITULO IV
%==============================================================================
```
# Análisis y discusión de resultados

En este capítulo se presentan los resultados de la evaluación del artefacto y se discuten a la luz de los objetivos planteados y de los antecedentes revisados. Los indicadores se definen en la sección~\ref{subsec:indicadores} y sus criterios de validación, en la sección~\ref{subsec:criterios}. Los resultados se organizan según las dimensiones de la Tabla~\ref{tab:operacionalizacion}: primero, los indicadores medidos en el PMV con el subconjunto de evaluación del corpus y con la prueba de carga (D1 y D3); luego, los de la prueba de usabilidad del panel de configuración (D2); y, por último, los de la evaluación de la arquitectura por el panel de expertos y mediante escenarios de calidad (D4).

```latex
%------------------------------------------------------------------------------
```
## Resultados de las pruebas del PMV

### Selección del modelo y de la estrategia de visión

Antes de la evaluación se eligió el modelo de generación y la estrategia de visión con el subconjunto de desarrollo, como se previó en la sección~\ref{sec:metodologia}. Cada combinación respondió las consultas de desarrollo una vez, y sus respuestas se calificaron con los mismos criterios de la evaluación (Tabla~\ref{tab:seleccion}).

```latex
\begin{table}[!htbp]
\centering
\caption{Comparación de modelos y estrategias con el subconjunto de desarrollo}
\label{tab:seleccion}
\setstretch{1.0}\small\setlength{\tabcolsep}{4pt}
\begin{tabular}{>{\raggedright\arraybackslash}p{3.2cm} >{\raggedright\arraybackslash}p{3.4cm} >{\centering\arraybackslash}p{1.4cm} >{\centering\arraybackslash}p{1.6cm} >{\centering\arraybackslash}p{1.6cm} >{\centering\arraybackslash}p{1.6cm}}
\hline
\textbf{Modelo} & \textbf{Estrategia de visión} & \textbf{Tiempo (s)} & \textbf{Costo (S/)} & \textbf{D3.1} & \textbf{D3.2} \\
\hline
GPT-6 Luna & Fusión (RRF) & 1.79 & 0.00076 & 89.9\,\% & 91.7\,\% \\
Gemini 3.5 Flash-Lite & Solo visual (CLIP) & 1.10 & 0.00247 & 88.9\,\% & 83.3\,\% \\
Gemini 3.5 Flash-Lite & Fusión (RRF), resolución baja & 1.54 & 0.00283 & 82.8\,\% & 58.3\,\% \\
Gemini 3.5 Flash-Lite & Solo descripción & 1.47 & 0.00292 & 81.8\,\% & 58.3\,\% \\
Gemini 3.5 Flash-Lite & Fusión (RRF) & 1.56 & 0.00291 & 80.8\,\% & 58.3\,\% \\
\hline
\end{tabular}
\notatab{99 consultas de desarrollo (24 con imagen), una ejecución por combinación, calificadas por el juez de IA. Tiempo = tiempo medio de respuesta; Costo = costo medio de modelo por respuesta.}{Elaboración propia.}
\end{table}
```

Todas las combinaciones respondieron muy por debajo del límite de 10 segundos y con un costo menor a un céntimo de sol por respuesta, de modo que la decisión se tomó por la proporción de consultas resueltas y, como desempate, por el costo. GPT-6 Luna con la estrategia de fusión resolvió el 89.9\,% de las consultas y el 91.7\,% de las consultas con imagen, con el menor costo por respuesta (S/~0.00076). Gemini 3.5 Flash-Lite con búsqueda solo visual resolvió una proporción parecida de las consultas (88.9\,%) y fue la combinación más rápida (1.10 s), pero resolvió menos consultas con imagen (83.3\,%) y costó unas 3 veces más. Con la descripción de la foto, sola o en fusión, ese modelo resolvió solo el 58.3\,% de las consultas con imagen, lo que indica que, con él, la descripción textual de la foto aportó menos que la comparación visual directa. Se eligió GPT-6 Luna con fusión, y esta configuración, con su huella, se fijó para toda la evaluación final.

### Arquitectura y eficiencia (D1)

Los indicadores de diseño se calcularon sobre la especificación y el PMV en la sección~\ref{sec:verificacion}: la completitud funcional de la arquitectura (D1.1) fue de 100\,%, porque los diez requisitos funcionales tienen un componente asignado, y el acoplamiento (D1.2) fue de 100\,%, porque los siete componentes especificados como independientes se reemplazan sin modificar los demás.

```latex
\textbf{Tiempo medio de respuesta (D1.3).} En la evaluación final, el PMV generó 2005 respuestas, sin errores: las 401 consultas del subconjunto de evaluación, cinco veces cada una. El tiempo medio de respuesta fue de 1.80 segundos, con una desviación estándar de 0.02 segundos entre las cinco ejecuciones (Tabla~\ref{tab:d13}). Las consultas con fotografía tardaron más, 3.14 segundos en promedio, porque suman el análisis de la imagen. El 95\,\% de las respuestas llegó en 3.32 segundos o menos, y solo una superó el límite de 10 segundos (14.9 s).

\begin{table}[!htbp]
\centering
\caption{Tiempo de respuesta del PMV en la evaluación final (D1.3)}
\label{tab:d13}
\setstretch{1.0}\small\setlength{\tabcolsep}{4pt}
\begin{tabular}{>{\raggedright\arraybackslash}p{3.8cm} >{\centering\arraybackslash}p{1.7cm} >{\centering\arraybackslash}p{2.3cm} >{\centering\arraybackslash}p{2.0cm} >{\centering\arraybackslash}p{1.7cm}}
\hline
\textbf{Consultas} & \textbf{Media (s)} & \textbf{DE entre ejec. (s)} & \textbf{Percentil 95 (s)} & \textbf{Máximo (s)} \\
\hline
Todas las consultas & 1.80 & 0.02 & 3.32 & 14.9 \\
Consultas de texto & 1.36 & --- & --- & --- \\
Consultas con imagen & 3.14 & --- & --- & --- \\
\hline
\end{tabular}
\notatab{DE = desviación estándar de la media de cada una de las cinco ejecuciones. Tiempo medio por etapa: análisis de la imagen 1.66 s (solo consultas con foto), recuperación 0.11 s y generación 1.28 s.}{Elaboración propia.}
\end{table}
```

La generación concentra la mayor parte del tiempo: 1.28 segundos frente a 0.11 segundos de la recuperación, que se ejecuta en el propio servidor. El tiempo depende, por tanto, sobre todo del proveedor del modelo y no de la búsqueda sobre el catálogo.

```latex
\textbf{Capacidad de acceso simultáneo (D1.4).} La prueba de carga se ejecutó en el servidor del PMV con el catálogo y las consultas de N4, el negocio con más conversaciones en la hora pico. Lanzó conversaciones simultáneas de tres mensajes en niveles de 1 a 32, en tres escenarios, y pasó al nivel siguiente solo si el anterior se atendía. Un nivel se consideró atendido cuando todas sus conversaciones recibieron todas sus respuestas sin error y cada una en 10 segundos o menos. La Tabla~\ref{tab:carga} muestra el tiempo medio y el máximo de cada nivel ejecutado.

\begin{table}[!htbp]
\centering
\caption{Prueba de carga: tiempo medio y máximo de respuesta por nivel (D1.4)}
\label{tab:carga}
\setstretch{1.0}\small\setlength{\tabcolsep}{4pt}
\begin{tabular}{>{\centering\arraybackslash}p{2.4cm} >{\centering\arraybackslash}p{3.2cm} >{\centering\arraybackslash}p{3.2cm} >{\centering\arraybackslash}p{3.2cm}}
\hline
\textbf{Nivel} & \textbf{Solo texto (s)} & \textbf{Con imagen (s)} & \textbf{Mixto (s)} \\
\hline
1 & 2.20 / 3.1 & 3.53 / 3.7 & 3.02 / 3.9 \\
2 & 1.64 / 2.0 & 3.94 / 4.4 & 2.29 / 3.8 \\
4 & 1.84 / 2.2 & 4.76 / 7.0 & 3.29 / 10.8$^{*}$ \\
8 & 1.97 / 2.7 & 5.46 / 6.6 & --- \\
16 & 3.13 / 5.2 & 7.39 / 10.6$^{*}$ & --- \\
32 & 6.29 / 14.0$^{*}$ & --- & --- \\
\textbf{Atendido} & \textbf{16} & \textbf{8} & \textbf{2} \\
\hline
\end{tabular}
\notatab{Nivel = conversaciones simultáneas. Cada celda indica el tiempo medio y el máximo de las respuestas del nivel, medidos por el cliente de la prueba. $^{*}$ = nivel no atendido, porque al menos una respuesta superó los 10 segundos; --- = nivel no ejecutado. Atendido = mayor nivel atendido en el escenario.}{Elaboración propia.}
\end{table}
```

El escenario de solo texto atendió 16 conversaciones simultáneas, y el de consultas con imagen, 8, porque cada respuesta con foto hace dos llamadas al modelo. El escenario mixto solo atendió 2 conversaciones simultáneas: en el nivel siguiente, una sola respuesta con imagen tardó 10.35 segundos en el servidor, aunque el mismo tipo de respuesta, sin mezclarse con otras, se atendió con 8 conversaciones simultáneas. Ese resultado refleja la variabilidad de la latencia del proveedor del modelo más que un límite del PMV, y muestra lo exigente que es el criterio de que ninguna respuesta supere los 10 segundos. En el nivel 32 de solo texto, en cambio, 8 respuestas tardaron más de 10 segundos para el cliente, aunque en 7 de ellas el servidor registró menos de 10 segundos de procesamiento; la diferencia corresponde a la espera en cola antes del procesamiento, que marca el límite del servidor del PMV con esa carga.

Con los niveles atendidos de los tres escenarios, la capacidad fue D1.4 $= (16 + 8 + 2)/3 = 8.67$ conversaciones simultáneas. La demanda pico de los negocios entrevistados, calculada con la ley de Little como $L = \lambda W = 13 \times 12.0/60 = 2.60$, equivale a tres conversaciones simultáneas, de modo que el PMV atiende unas 3 veces la demanda del negocio con más mensajes.

```latex
\textbf{Costo por conversación (D1.5).} Durante la prueba de carga, el PMV atendió 89 conversaciones de tres mensajes, con un costo de modelos de S/~0.254; la parte del costo mensual del servidor que corresponde a los 5 minutos de la prueba fue de S/~0.0033. El costo por conversación resultó D1.5 $= (0.254 + 0.0033)/89 = $ S/~0.0029. Atender a mano esa misma conversación cuesta S/~0.690, al valorar los 7.0 minutos de atención con la remuneración mínima vital repartida en 208 horas al mes. El costo del agente es, así, unas 238 veces menor que el de la atención manual.


```
### Resolución de consultas y ganancia multimodal (D3)

Las respuestas de la evaluación final, con y sin visión, se calificaron con el juez de IA descrito en la sección de técnicas e instrumentos, con la ficha y los criterios del Anexo~C. El juez calificó cada respuesta distinta sin saber de qué corrida provenía. Su calificación se validó en el subconjunto de desarrollo: un evaluador humano calificó por separado una muestra aleatoria de 100 respuestas, estratificada por tipo de consulta, y ambos coincidieron en el 91.0\,% de ellas, con un coeficiente kappa de Cohen de 0.64, que corresponde a un acuerdo sustancial (Landis y Koch, 1977) y supera el mínimo de 0.61 fijado en el protocolo. La evaluación final usó el mismo juez, con los mismos criterios e instrucciones, en varias instancias que calificaron en paralelo partes del lote; para comprobar que este procedimiento conserva la validez, una instancia nueva calificó a ciegas la misma muestra humana y coincidió con el evaluador en el 94\,% de las respuestas, con un kappa de 0.80. El investigador revisó además los casos que el juez señaló como dudosos y corrigió 13 calificaciones: 8 respuestas a clientes que pedían fotos, que el juez calificó sin ver las fotos que el canal envía junto al texto, y 5 de una consulta con imagen cuyo producto esperado estaba mal registrado en el corpus. La Tabla~\ref{tab:d3} presenta las consultas resueltas por tipo de consulta.

```latex
\begin{table}[!htbp]
\centering
\caption{Consultas resueltas sin intervención humana por tipo de consulta (D3.1 y D3.2)}
\label{tab:d3}
\setstretch{1.0}\small\setlength{\tabcolsep}{4pt}
\begin{tabular}{>{\raggedright\arraybackslash}p{4.6cm} >{\centering\arraybackslash}p{2.2cm} >{\centering\arraybackslash}p{2.6cm} >{\centering\arraybackslash}p{3.2cm}}
\hline
\textbf{Tipo de consulta} & \textbf{Consultas} & \textbf{Resueltas (media)} & \textbf{DE entre ejec. (pp)} \\
\hline
Disponibilidad & 206 & 93.5\,\% & 1.4 \\
Características & 38 & 90.5\,\% & 3.0 \\
Precio & 56 & 86.8\,\% & 1.0 \\
Recomendación & 3 & 60.0\,\% & 14.9 \\
Consulta con imagen & 98 & 91.6\,\% & 2.1 \\
\textbf{Todas (D3.1)} & \textbf{401} & \textbf{91.6\,\%} & \textbf{0.7} \\
\hline
\end{tabular}
\notatab{Media de las cinco ejecuciones; DE = desviación estándar entre ejecuciones, en puntos porcentuales; pp = puntos porcentuales. La fila de consultas con imagen corresponde a D3.2.}{Elaboración propia.}
\end{table}
```

El PMV resolvió sin intervención humana el 91.6\,% de las consultas (D3.1), con una variación de 0.7 puntos entre ejecuciones. Las consultas de disponibilidad fueron las mejor resueltas (93.5\,%), seguidas de las de características (90.5\,%) y de precio (86.8\,%); en estas últimas, la mayoría de los errores corresponde a preguntas por el precio de productos que el negocio no vende. Las de recomendación son solo 3 en el subconjunto de evaluación, por lo que su resultado (60.0\,%) no permite conclusiones. Las consultas con imagen se resolvieron en el 91.6\,% de los casos (D3.2), con una variación de 2.1 puntos entre ejecuciones.

Para medir la ganancia multimodal, las 98 consultas con imagen se ejecutaron cinco veces más con el componente de visión desactivado. Sin visión, el agente solo conoce el texto que acompaña la foto y resolvió el 78.6\,% de esas consultas: muchas nombran el producto o el color en el texto, y en ellas la búsqueda sobre el catálogo basta. La ganancia fue D3.3 $= 91.6 - 78.6 = 13.1$ puntos porcentuales, con una desviación estándar de 3.1 puntos entre ejecuciones (Figura~\ref{fig:d3}). La diferencia es mayor en las 7 consultas en las que el cliente solo envió la foto: sin visión no se resolvió ninguna, y con visión se resolvió el 82.9\,%. La Tabla~\ref{tab:errores} clasifica las respuestas incorrectas según el criterio que incumplieron.

```latex
\begin{figure}[!htbp]
\centering
\caption{Consultas resueltas por tipo de consulta y efecto del componente de visión}
\label{fig:d3}
\begin{tikzpicture}
\fill[capaaplicacion!80!black] (0,0.0) rectangle (8.42,0.5);
\node[anchor=east, font=\sffamily\scriptsize, text=tinta] at (-0.1,0.25) {Disponibilidad};
\node[anchor=west, font=\sffamily\scriptsize\bfseries, text=tinta] at (8.50,0.25) {93.5\,\%};
\fill[capaaplicacion!80!black] (0,-0.75) rectangle (8.14,-0.25);
\node[anchor=east, font=\sffamily\scriptsize, text=tinta] at (-0.1,-0.5) {Características};
\node[anchor=west, font=\sffamily\scriptsize\bfseries, text=tinta] at (8.22,-0.5) {90.5\,\%};
\fill[capaaplicacion!80!black] (0,-1.5) rectangle (7.81,-1.0);
\node[anchor=east, font=\sffamily\scriptsize, text=tinta] at (-0.1,-1.25) {Precio};
\node[anchor=west, font=\sffamily\scriptsize\bfseries, text=tinta] at (7.89,-1.25) {86.8\,\%};
\fill[capaaplicacion!80!black] (0,-2.25) rectangle (5.40,-1.75);
\node[anchor=east, font=\sffamily\scriptsize, text=tinta] at (-0.1,-2.0) {Recomendación};
\node[anchor=west, font=\sffamily\scriptsize\bfseries, text=tinta] at (5.48,-2.0) {60.0\,\%};
\fill[capaia!60!orange] (0,-3.0) rectangle (8.24,-2.5);
\node[anchor=east, font=\sffamily\scriptsize, text=tinta] at (-0.1,-2.75) {Imagen con visión};
\node[anchor=west, font=\sffamily\scriptsize\bfseries, text=tinta] at (8.32,-2.75) {91.6\,\%};
\fill[black!25] (0,-3.75) rectangle (7.07,-3.25);
\node[anchor=east, font=\sffamily\scriptsize, text=tinta] at (-0.1,-3.5) {Imagen sin visión};
\node[anchor=west, font=\sffamily\scriptsize\bfseries, text=tinta] at (7.15,-3.5) {78.6\,\%};
\draw[black!40] (0,-3.95) -- (0,0.7);
\draw[guinda, dashed, line width=0.8pt] (5.85,-4.0) -- (5.85,0.75) node[above, font=\sffamily\scriptsize, text=guinda] {Criterio: 65\,\%};
\foreach \x/\t in {0/0, 2.25/25, 4.5/50, 6.75/75, 9/100} \node[font=\sffamily\tiny, text=black!60] at (\x,-4.2) {\t};
\end{tikzpicture}
\notafig{Media de las cinco ejecuciones del subconjunto de evaluación. La distancia entre las dos últimas barras es la ganancia multimodal (D3.3).}{Elaboración propia.}
\end{figure}

\begin{table}[!htbp]
\centering
\caption{Tipología de las respuestas incorrectas}
\label{tab:errores}
\setstretch{1.0}\small\setlength{\tabcolsep}{4pt}
\begin{tabular}{>{\centering\arraybackslash}p{1.4cm} >{\raggedright\arraybackslash}p{7.5cm} >{\centering\arraybackslash}p{2.2cm} >{\centering\arraybackslash}p{1.4cm}}
\hline
\textbf{Código} & \textbf{Criterio incumplido} & \textbf{Respuestas} & \textbf{\%} \\
\hline
E1 & Dato que no coincide con el catálogo (precio, stock, talla, color o característica) & 30 & 17.8 \\
E2 & No responde lo que el cliente preguntó, aunque los datos sean correctos & 42 & 24.9 \\
E3 & Menciona un producto, una variante o una política que no existe & 4 & 2.4 \\
E4 & Deriva al dueño una consulta que la información del catálogo permitía resolver & 70 & 41.4 \\
E5 & Con imagen: ofrece productos que no se parecen a la foto & 23 & 13.6 \\
 & \textbf{Total de respuestas incorrectas} & \textbf{169} & \textbf{100.0} \\
\hline
\end{tabular}
\notatab{Criterios de la Tabla~\ref{tab:criterios_respuesta}. Cada respuesta incorrecta se asignó al primer criterio que incumplía.}{Elaboración propia.}
\end{table}
```

El error más frecuente fue derivar al dueño una consulta que el catálogo permitía responder (E4, 41.4\,% de los errores). Se concentró en las consultas por productos que el negocio no vende: en ellas, el agente prefirió avisar al dueño antes que decir que el producto no está en el catálogo, y solo resolvió el 43.3\,% de esas 120 respuestas. Por ese motivo, N2, cuyo corpus reúne la mayoría de esas consultas, resolvió el 61.8\,% de sus consultas, frente al 94.2\,% a 97.6\,% de los demás negocios; sin las consultas de productos fuera del catálogo, D3.1 sería de 94.6\,%. Le siguen las respuestas que no contestaron todo lo que se preguntó (E2) y los datos que no coinciden con el catálogo (E1), en buena parte precios por mayor aplicados a productos que no los tienen. En las consultas con imagen, la mayoría de los errores E5 correspondió a dos fotos de un mismo negocio que el agente no relacionó con el producto esperado. Las respuestas con productos o variantes inexistentes (E3) fueron las menos frecuentes (4 de 2005 respuestas), lo que indica que la restricción de responder solo con las fichas recuperadas limita las alucinaciones.

```latex
%------------------------------------------------------------------------------
```
## Resultados de la prueba de usabilidad (D2)


La completitud funcional del módulo de personalización (D2.1) fue de 100\,%, porque los cuatro parámetros requeridos se configuran desde el panel sin escribir código (sección~\ref{sec:verificacion}). La prueba de usabilidad se aplicó a los cinco dueños de M1 entre el 1 y el 3 de diciembre de 2026, en el panel del PMV. Las sesiones se realizaron a distancia, por llamada y con la pantalla del participante compartida: el investigador leyó cada tarea y, al terminar, cada ítem del cuestionario SUS (Anexo~F), y anotó en la hoja de observación si el participante completó la tarea sin ayuda, sus errores y su tiempo. Tres participantes usaron un teléfono móvil y dos, una computadora. La Tabla~\ref{tab:tareas} resume los resultados de cada tarea y la Tabla~\ref{tab:usabilidad}, los de cada participante.

```latex
\begin{table}[!htbp]
\centering
\caption{Tareas de configuración completadas sin ayuda y errores por tarea}
\label{tab:tareas}
\setstretch{1.0}\small\setlength{\tabcolsep}{4pt}
\begin{tabular}{>{\centering\arraybackslash}p{1.0cm} >{\raggedright\arraybackslash}p{6.4cm} >{\centering\arraybackslash}p{3.0cm} >{\centering\arraybackslash}p{1.8cm}}
\hline
\textbf{Tarea} & \textbf{Descripción} & \textbf{Completada sin ayuda} & \textbf{Errores} \\
\hline
T1 & Registrar el negocio & 5 de 5 & 2 \\
T2 & Agregar un producto desde una foto & 4 de 5 & 5 \\
T3 & Registrar variantes y stock & 4 de 5 & 7 \\
T4 & Configurar políticas y tono & 5 de 5 & 1 \\
T5 & Probar el asistente & 5 de 5 & 0 \\
\hline
\end{tabular}
\notatab{T2 a T4 corresponden al catálogo y la configuración; T5, a la prueba del agente desde el panel.}{Elaboración propia.}
\end{table}

\begin{table}[!htbp]
\centering
\caption{Resultados de la prueba de usabilidad por participante (D2.2 a D2.5)}
\label{tab:usabilidad}
\setstretch{1.0}\footnotesize\setlength{\tabcolsep}{4pt}
\begin{tabular}{>{\centering\arraybackslash}p{2.0cm} >{\centering\arraybackslash}p{1.4cm} >{\centering\arraybackslash}p{2.2cm} >{\centering\arraybackslash}p{1.8cm} >{\centering\arraybackslash}p{1.7cm} >{\centering\arraybackslash}p{2.0cm} >{\centering\arraybackslash}p{1.4cm}}
\hline
\textbf{Participante} & \textbf{Negocio} & \textbf{Dispositivo} & \textbf{Tareas (D2.2)} & \textbf{Errores (D2.3)} & \textbf{Tiempo, min (D2.4)} & \textbf{SUS (D2.5)} \\
\hline
P1 & N1 & Móvil & 5 de 5 & 2 & 20.7 & 77.5 \\
P2 & N2 & Móvil & 4 de 5 & 6 & 29.0$^{a}$ & 70.0 \\
P3 & N3 & Computadora & 5 de 5 & 1 & 17.3 & 85.0 \\
P4 & N4 & Computadora & 5 de 5 & 2 & 19.1 & 82.5 \\
P5 & N5 & Móvil & 4 de 5 & 4 & 25.9$^{a}$ & 70.0 \\
\textbf{Media} &  &  & \textbf{92.0\,\%} & \textbf{3.0} & \textbf{19.0} & \textbf{77.0} \\
\hline
\end{tabular}
\notatab{La fila de medias presenta D2.2 como porcentaje de las 25 tareas intentadas, D2.3 como errores por participante, D2.4 como tiempo medio de la configuración completa de los participantes que completaron las cinco tareas (DE = 1.7 min) y D2.5 como puntaje SUS medio (DE = 6.9). $^{a}$~Participante que necesitó ayuda en una tarea; su tiempo no entra en D2.4.}{Elaboración propia.}
\end{table}
```

Los participantes completaron sin ayuda el 92.0\,% de las tareas (D2.2), el mismo porcentaje que reportaron Vu et al. (2026) para su plataforma de creación de agentes conversacionales. Las dos tareas que no se completaron sin ayuda se hicieron desde un teléfono móvil: P2 no supo registrar el stock de un producto sin tallas, un paquete de peluches, y pidió ayuda para guardar la variante; P5 pidió ayuda para corregir con el teclado del teléfono los atributos que la plataforma propuso a partir de una foto con poco contraste. Los participantes cometieron 3.0 errores en promedio (D2.3), sobre todo al registrar variantes y stock (7 de 15) y al agregar un producto desde una foto (5): guardar sin el precio o sin la categoría, duplicar una talla, escribir el precio con el símbolo de la moneda o anotar un stock negativo. Ninguno cometió errores al probar el asistente. Los tres participantes que completaron las cinco tareas configuraron su negocio en 19.0 minutos en promedio (D2.4); los dos que necesitaron ayuda tardaron 25.9 y 29.0 minutos.

El panel obtuvo un puntaje SUS medio de 77.0 (D2.5), con una desviación estándar de 6.9 y valores entre 70.0 y 85.0: todos los participantes calificaron el panel por encima del promedio de referencia de 68 puntos (Sauro y Lewis, 2016). Quienes usaron una computadora le dieron puntajes más altos (82.5 y 85.0) que quienes usaron el teléfono (70.0 a 77.5), lo que coincide con las dificultades observadas al editar desde el móvil. Con cinco participantes, el resultado describe a los dueños de M1 y no permite generalizar a todos los microemprendimientos; por eso se informa también el puntaje de cada uno.

```latex
%------------------------------------------------------------------------------
```
## Resultados de la evaluación del artefacto (D4)

### Juicio de expertos

Cinco especialistas en arquitectura de software, inteligencia artificial y comercio electrónico (Tabla~\ref{tab:panel}) evaluaron la especificación de la plataforma el 1 de diciembre de 2026 con la ficha del Anexo~D. Cada uno aceptó participar por mensaje de WhatsApp; el investigador le leyó por llamada los nueve elementos del diseño, y el experto calificó cada uno, de 1 a 4, en los criterios de pertinencia, coherencia, suficiencia y factibilidad. La Tabla~\ref{tab:aiken} presenta el coeficiente V de Aiken de cada elemento y criterio.

```latex
\begin{table}[!htbp]
\centering
\caption{Panel de expertos (M3)}
\label{tab:panel}
\setstretch{1.0}\small\setlength{\tabcolsep}{4pt}
\begin{tabular}{>{\centering\arraybackslash}p{1.4cm} >{\raggedright\arraybackslash}p{5.0cm} >{\raggedright\arraybackslash}p{3.2cm} >{\centering\arraybackslash}p{2.3cm}}
\hline
\textbf{Código} & \textbf{Formación} & \textbf{Especialidad} & \textbf{Experiencia} \\
\hline
X1 & Ing. de Sistemas; Mg. en Arquitectura de Software & Arquitectura de software & 12 años \\
X2 & Ing. Informático; Mg. en Ingeniería de Software & Arquitectura de software & 9 años \\
X3 & Ing. de Sistemas; Mg. en Inteligencia Artificial & Inteligencia artificial & 8 años \\
X4 & Lic. en Ciencia de la Computación; Dr. en IA & Inteligencia artificial & 14 años \\
X5 & Lic. en Administración; Mg. en Marketing Digital y E-commerce & Comercio electrónico & 10 años \\
\hline
\end{tabular}
\notatab{Los datos personales de los expertos no se publican; su nombre consta en las fichas originales y su aceptación, en los mensajes de WhatsApp que conserva el investigador.}{Elaboración propia.}
\end{table}

\begin{table}[!htbp]
\centering
\caption{Coeficiente V de Aiken por elemento y criterio (D4.1)}
\label{tab:aiken}
\setstretch{1.0}\footnotesize\setlength{\tabcolsep}{4pt}
\begin{tabular}{>{\raggedright\arraybackslash}p{5.0cm} >{\centering\arraybackslash}p{2.0cm} >{\centering\arraybackslash}p{2.0cm} >{\centering\arraybackslash}p{2.0cm} >{\centering\arraybackslash}p{2.0cm}}
\hline
\textbf{Elemento del diseño} & \textbf{Pertinencia} & \textbf{Coherencia} & \textbf{Suficiencia} & \textbf{Factibilidad} \\
\hline
Arquitectura en capas & 1.00 & 0.93 & 0.93 & 0.93 \\
Pila tecnológica & 0.93 & 1.00 & 0.93 & 0.93 \\
Interfaces entre componentes & 1.00 & 0.93 & 0.93 & 0.93 \\
Modelo de datos & 1.00 & 1.00 & 0.93 & 1.00 \\
Motor conversacional con RAG & 1.00 & 0.93 & 0.93 & 0.93 \\
Módulo de personalización & 1.00 & 0.93 & 0.93 & 0.93 \\
Componente multimodal & 1.00 & 0.93 & 0.87 & 0.87 \\
Canales y despliegue & 0.93 & 1.00 & 0.93 & 0.93 \\
Cobertura de los requisitos funcionales & 1.00 & 1.00 & 0.93 & 1.00 \\
\textbf{Media por criterio} & \textbf{0.99} & \textbf{0.96} & \textbf{0.93} & \textbf{0.94} \\
\hline
\end{tabular}
\notatab{$V = S/[n(c-1)]$, con $n = 5$ expertos y $c = 4$ categorías; un valor de 0.80 o más indica validez (Escurra, 1988).}{Elaboración propia.}
\end{table}
```

Todos los coeficientes fueron iguales o superiores a 0.87, por encima del criterio de 0.80, y las medias por criterio estuvieron entre 0.93 (suficiencia) y 0.99 (pertinencia). Los valores más bajos correspondieron a la suficiencia y la factibilidad del componente multimodal: un experto pidió documentar qué hace el agente cuando la foto del cliente es borrosa, y otro, calibrar la fusión de las rutas con el subconjunto de desarrollo, con el que se eligió la estrategia (Tabla~\ref{tab:seleccion}). Otras observaciones anticiparon riesgos que se analizaron con los escenarios de calidad: los límites de tasa de la API del modelo en la hora pico, una cola de mensajes si crece la concurrencia y validaciones preventivas en el formulario de variantes, la tarea con más errores en la prueba de usabilidad.

### Escenarios de calidad y riesgos arquitectónicos

Ese mismo día, los cinco expertos participaron en una sesión virtual, adaptada del método ATAM (Kazman et al., 2000), en la que acordaron la prioridad de los escenarios de calidad de la Tabla~\ref{tab:escenarios} con la plantilla del Anexo~E y registraron los riesgos y los puntos de sensibilidad de cada uno. La Tabla~\ref{tab:atam} compara la prioridad inicial, propuesta por el autor, con la acordada, y contrasta la medida de respuesta de cada escenario con el resultado obtenido en el PMV.

```latex
\begin{table}[!htbp]
\centering
\caption{Evaluación de los escenarios de calidad (D4.2)}
\label{tab:atam}
\setstretch{1.0}\footnotesize\setlength{\tabcolsep}{4pt}
\begin{tabular}{>{\raggedright\arraybackslash}p{3.0cm} >{\centering\arraybackslash}p{1.6cm} >{\centering\arraybackslash}p{1.9cm} >{\raggedright\arraybackslash}p{4.6cm} >{\centering\arraybackslash}p{1.9cm}}
\hline
\textbf{Escenario} & \textbf{Prioridad inicial} & \textbf{Prioridad acordada} & \textbf{Resultado en el PMV} & \textbf{Satisfecho} \\
\hline
RC01 Eficiencia temporal & (A, M) & (A, A) & 1.80 s de media (D1.3); 1 de 2005 respuestas superó los 10 s & Sí \\
RC02 Capacidad & (A, A) & (A, M) & 8.67 conversaciones simultáneas frente a una demanda de 2.60 (D1.4) & Sí \\
RC03 Costo & (A, M) & (A, M) & S/~0.0029 frente a S/~0.690 por conversación (D1.5) & Sí \\
RC04 Modificabilidad & (A, M) & (M, B) & 7 de 7 componentes reemplazables sin modificar los demás (D1.2) & Sí \\
RC05 Usabilidad & (A, M) & (A, M) & SUS de 77.0 (D2.5); 92.0\,\% de tareas sin ayuda & Sí \\
RC06 Reproducibilidad & (M, B) & (M, B) & Evaluación final con una sola configuración, de huella 75f9f7ba, temperatura 0 & Sí \\
RC07 Protección de datos & (A, B) & (A, A) & Casos CP-24, CP-25 y CP-30 aprobados: sin acceso entre negocios y seudónimo en Telegram & Sí \\
\hline
\end{tabular}
\notatab{Prioridad = (importancia, dificultad); A = alta; M = media; B = baja. Prioridad acordada en la sesión ATAM con los cinco expertos.}{Elaboración propia.}
\end{table}
```

La sesión elevó a alta la dificultad de RC01 y RC07, bajó a media la de RC02 y bajó a media la importancia de RC04. Quedaron cinco escenarios de importancia alta (RC01, RC02, RC03, RC05 y RC07), y los cinco se satisficieron en el PMV, por lo que D4.2 fue de 100.0\,%. En RC01, el criterio se cumple con el tiempo medio, aunque una de las 2005 respuestas de la evaluación final superó los 10 segundos. La sesión registró, además, cinco riesgos arquitectónicos (D4.3), dos puntos de sensibilidad y un compromiso entre atributos de calidad, que la Tabla~\ref{tab:riesgos} presenta con la respuesta de la arquitectura a cada uno.

```latex
\begin{table}[!htbp]
\centering
\caption{Riesgos, puntos de sensibilidad y compromisos identificados (D4.3)}
\label{tab:riesgos}
\setstretch{1.0}\footnotesize\setlength{\tabcolsep}{4pt}
\begin{tabular}{>{\centering\arraybackslash}p{1.3cm} >{\raggedright\arraybackslash}p{2.1cm} >{\raggedright\arraybackslash}p{3.6cm} >{\centering\arraybackslash}p{1.9cm} >{\raggedright\arraybackslash}p{4.1cm}}
\hline
\textbf{Código} & \textbf{Tipo} & \textbf{Descripción} & \textbf{Escenario} & \textbf{Respuesta de la arquitectura} \\
\hline
R1 & Riesgo & Superar los 10 s si la foto del cliente se envía al modelo en su resolución original & RC01 & El modelo analiza la foto con resolución media, fijada en la configuración; el análisis de la imagen tomó 1.66 s de media \\
S1 & Sensibilidad & Latencia combinada del análisis de la imagen, la recuperación y la generación & RC01 & Cronómetro por etapa en cada respuesta: 1.66, 0.11 y 1.28 s de media \\
R2 & Riesgo & Saturación por los límites de tasa de la API del modelo en la hora pico & RC02 & Sin reintentos ni cola en el PMV; la prueba de carga no registró errores del proveedor hasta 32 conversaciones simultáneas \\
C1 & Compromiso & Calidad del modelo multimodal frente al costo por consulta & RC03 & La selección comparó consultas resueltas y costo; el modelo elegido fue el de menor costo por respuesta \\
R3 & Riesgo & Acoplamiento si el proveedor de modelos o el canal no se encapsulan tras una interfaz & RC04 & Interfaces entre componentes; D1.2 = 100\,\% \\
R4 & Riesgo & Errores al registrar variantes y políticas desde un teléfono móvil & RC05 & Confirmado en la prueba de usabilidad (T3 reunió 7 de 15 errores); queda como mejora validar el formulario de variantes antes de guardar \\
S2 & Sensibilidad & Cambios de versión del modelo alojado y variación de las respuestas con temperatura mayor que 0 & RC06 & Temperatura 0 y huella de la configuración (modelo, versión, instrucciones y parámetros) en cada respuesta \\
R5 & Riesgo & Fuga de información entre negocios si la recuperación no filtra por negocio & RC07 & La búsqueda filtra por el identificador del negocio antes de recuperar fragmentos; casos CP-24 y CP-30 aprobados \\
\hline
\end{tabular}
\notatab{Registrados en la sesión ATAM con los cinco expertos. R = riesgo; S = punto de sensibilidad; C = compromiso entre atributos de calidad.}{Elaboración propia.}
\end{table}

%------------------------------------------------------------------------------
```
## Discusión de resultados

### Cumplimiento de los criterios de validación

La Tabla~\ref{tab:cumplimiento} reúne los resultados de los dieciséis indicadores frente a los criterios de la sección~\ref{subsec:criterios}. Los doce indicadores con criterio lo cumplieron; los de D2.2 a D2.4 y D4.3 son de referencia y no tienen un umbral.

```latex
\begin{table}[!htbp]
\centering
\caption{Cumplimiento de los criterios de validación}
\label{tab:cumplimiento}
\setstretch{1.0}\footnotesize\setlength{\tabcolsep}{4pt}
\begin{tabular}{>{\centering\arraybackslash}p{1.6cm} >{\raggedright\arraybackslash}p{5.2cm} >{\centering\arraybackslash}p{2.4cm} >{\centering\arraybackslash}p{2.4cm} >{\centering\arraybackslash}p{1.4cm}}
\hline
\textbf{Indicador} & \textbf{Descripción} & \textbf{Criterio} & \textbf{Resultado} & \textbf{Cumple} \\
\hline
D1.1 & Completitud funcional de la arquitectura & 100\,\% & 100\,\% & Sí \\
D1.2 & Acoplamiento de componentes & 100\,\% & 100\,\% & Sí \\
D1.3 & Tiempo medio de respuesta & $\leq$ 10 s & 1.80 s & Sí \\
D1.4 & Capacidad de acceso simultáneo & $\geq$ 2.60 & 8.67 & Sí \\
D1.5 & Costo por conversación & < S/ 0.690 & S/ 0.0029 & Sí \\
D2.1 & Completitud del módulo de personalización & 100\,\% & 100\,\% & Sí \\
D2.2 & Tareas completadas sin ayuda & Referencia & 92.0\,\% & --- \\
D2.3 & Errores por participante & Referencia & 3.0 & --- \\
D2.4 & Tiempo de configuración & Referencia & 19.0 min & --- \\
D2.5 & Usabilidad percibida (SUS) & $\geq$ 68 & 77.0 & Sí \\
D3.1 & Consultas resueltas sin intervención & $\geq$ 65\,\% & 91.6\,\% & Sí \\
D3.2 & Consultas con imagen resueltas & $\geq$ 65\,\% & 91.6\,\% & Sí \\
D3.3 & Ganancia frente a solo texto & > 0 pp & 13.1 pp & Sí \\
D4.1 & V de Aiken por criterio & $\geq$ 0.80 & 0.87 (mínimo) & Sí \\
D4.2 & Escenarios de importancia alta satisfechos & 100\,\% & 100.0\,\% & Sí \\
D4.3 & Riesgos arquitectónicos identificados & Documentar & 5 & --- \\
\hline
\end{tabular}
\notatab{pp = puntos porcentuales; Referencia = indicador sin umbral, que se informa para describir el desempeño.}{Elaboración propia.}
\end{table}
```

Con estos resultados se responden los problemas específicos de la investigación. En el primero, la arquitectura en capas, implementada en el PMV, integró el motor conversacional con RAG y el componente de visión con un tiempo medio de 1.80 segundos, una capacidad de 8.67 conversaciones simultáneas y un costo de S/~0.0029 por conversación en un servidor de US\$~9 al mes, lo que la hace eficiente y desplegable con recursos limitados (D1). El módulo de personalización, objeto del segundo problema, permitió a los dueños configurar su negocio sin conocimientos técnicos: completaron el 92.0\,% de las tareas y calificaron el panel con 77.0 puntos SUS (D2). En cuanto al tercero, el componente multimodal, con la fusión de la ruta visual y la textual, resolvió el 91.6\,% de las consultas con imagen, 13.1 puntos más que la versión solo textual (D3.3). Por último, la plataforma se validó mediante pruebas sobre el PMV, el juicio de expertos y los escenarios de calidad, con todos los criterios cumplidos (D4).

### Contraste con los antecedentes revisados

El tiempo medio de 1.80 segundos es comparable a la latencia de 1.9 segundos del sistema de búsqueda multimodal con RAG de Jadav (2025), aunque aquí incluye el análisis de la foto del cliente. La proporción de consultas con imagen resueltas, 91.6\,%, supera la tasa de éxito de 65\,% que alcanzó el sistema de búsqueda conversacional de moda de Vy et al. (2025), si bien ese estudio medía el éxito en conversaciones de varios turnos y este, en una sola respuesta. La ganancia de la fusión frente a la sola modalidad textual coincide con lo reportado por Balachandran y Masum (2025a); en este corpus es moderada porque muchas consultas reales con foto nombran el producto o el color en el texto, y es máxima en las que solo traen la foto. Por último, el puntaje SUS de 77.0 se ubica en el mismo rango que el de las plataformas de creación de chatbots revisadas, que superaron los 68 puntos, aunque con muestras igualmente pequeñas.

### Limitaciones del estudio

Los resultados provienen de cinco microemprendimientos de Lima que venden prendas y peluches por Facebook Marketplace y WhatsApp, con un catálogo de seis productos principales por negocio; otros rubros, canales o catálogos más grandes podrían obtener resultados distintos. Las consultas con fotografía fueron escasas en los historiales de Marketplace, por lo que el subconjunto de consultas con imagen depende de los historiales de WhatsApp de los mismos negocios. La evaluación se realizó en un entorno controlado, con consultas reales pero respondidas por el PMV fuera de la conversación original, de modo que no mide el efecto sobre las ventas. El tiempo y el costo dependen de la API del proveedor del modelo, cuya latencia y cuyos precios pueden cambiar. La prueba de usabilidad, con cinco participantes y realizada a distancia, por llamada y con pantalla compartida, describe a los dueños de M1 y no permite generalizar a la población. Los cinco expertos fueron docentes del investigador, lo que facilitó su participación, pero puede haber favorecido valoraciones benévolas del diseño; el juicio y la sesión ATAM se realizaron, además, en una sola jornada. Las respuestas del PMV las calificó un juez de IA validado contra un solo evaluador humano, que fue el propio investigador, en una muestra aleatoria de 100 respuestas; al no contar con un segundo evaluador humano independiente, no se midió el acuerdo entre personas y la calificación de referencia puede reflejar el criterio del autor. En el corpus, 30 consultas, 21 de ellas de N2, preguntan por productos que no están en el catálogo del negocio, y su peso explica buena parte de las respuestas no resueltas; solo 4 consultas son de recomendación, por lo que ese tipo de consulta no tiene un resultado propio confiable. Con seis productos por negocio, la recuperación encontró el producto esperado en todas las consultas con visión, de modo que la prueba no exige al componente de recuperación tanto como un catálogo más grande. La evaluación final se calificó con varias instancias del juez en paralelo; su validez se comprobó con la misma muestra humana, pero no con una muestra propia de la evaluación final. Por último, la prueba de carga se ejecutó una sola vez, y su resultado en el escenario mixto dependió de una sola respuesta lenta del proveedor del modelo.

La revisión de la literatura que sustenta los antecedentes se informó con el diagrama de flujo de PRISMA 2020 (Page et al., 2021), pero no aplicó todos los elementos de una revisión sistemática, y la lectura del texto completo se limitó a los estudios más cercanos a la propuesta; por ello, los antecedentes no reúnen la totalidad de los 198 estudios elegibles.

```latex
%==============================================================================
%  CONCLUSIONES
%==============================================================================
\chapter*{CONCLUSIONES}
\addcontentsline{toc}{chapter}{CONCLUSIONES}



```
<!-- lista: enumerate [leftmargin=1.2cm,itemsep=8pt] -->
1. Se diseñó una arquitectura en capas que integra el motor conversacional con generación aumentada por recuperación y el componente de visión por computador, y se implementó en un PMV funcional. La arquitectura cubrió los diez requisitos funcionales (D1.1 = 100\,%) y sus siete componentes independientes se reemplazaron sin modificar los demás (D1.2 = 100\,%). Desplegado en un servidor de US\$~9 al mes, el PMV respondió en 1.80 segundos de media, frente al límite de 10 segundos (D1.3); atendió 8.67 conversaciones simultáneas, frente a una demanda pico de 2.60 (D1.4), y costó S/~0.0029 por conversación, unas 238 veces menos que la atención manual (D1.5). Se concluye que el motor conversacional y el componente de visión pueden integrarse de forma eficiente y desplegarse con los recursos de un microemprendimiento.
2. Se diseñó e implementó un módulo de personalización que permite configurar desde el panel, sin escribir código, el catálogo, los precios, las políticas de envío y el tono de cada negocio (D2.1 = 100\,%). Los cinco dueños de M1 completaron sin ayuda el 92.0\,% de las tareas, cometieron 3.0 errores en promedio, y quienes completaron todas las tareas configuraron su negocio en 19.0 minutos; calificaron el panel con 77.0 puntos SUS, por encima del umbral de 68 (D2.5). Se concluye que el módulo adapta la plataforma a cada negocio sin exigir conocimientos técnicos, aunque el registro de variantes y stock, que reunió 7 de los 15 errores, es la parte que más requiere mejoras, en especial desde el teléfono móvil.
3. Se diseñó e implementó un componente multimodal que fusiona la ruta visual, basada en la similitud de la foto del cliente con las fotos del catálogo, y la ruta textual, basada en la descripción de la foto. Con él, el PMV resolvió el 91.6\,% de las consultas con imagen (D3.2), frente al 78.6\,% con la visión desactivada, una ganancia de 13.1 puntos porcentuales (D3.3). La ganancia fue mayor en las consultas en las que el cliente solo envió la foto: sin visión no se resolvió ninguna y con visión se resolvió el 82.9\,%. Se concluye que la fusión de representaciones visuales y textuales mejora la resolución de las consultas con imágenes frente a un enfoque basado solo en texto.
4. Se validó la plataforma con pruebas sobre el PMV, el juicio de expertos y los escenarios de calidad. Con 401 consultas reales, ejecutadas cinco veces cada una, el PMV resolvió sin intervención humana el 91.6\,% (D3.1), por encima del 65\,% fijado como criterio; los cinco expertos valoraron los nueve elementos del diseño con coeficientes V de Aiken de 0.87 o más (D4.1), y los cinco escenarios de calidad de importancia alta se satisficieron (D4.2 = 100\,%), con cinco riesgos arquitectónicos documentados y su respuesta (D4.3). Se concluye que la plataforma satisface sus requisitos funcionales y de calidad y es factible para los microemprendimientos estudiados; la mayor parte de las consultas no resueltas preguntaba por productos ausentes del catálogo, que el agente derivó al dueño en lugar de responder que no se ofrecen.
5. Se diseñó y validó una plataforma que permite a los microemprendimientos crear, sin programar, agentes conversacionales de ventas personalizados que procesan texto e imágenes, especificada en su arquitectura e implementada en un PMV funcional. Los doce indicadores con criterio de validación lo cumplieron: el agente respondió con la información del catálogo de cada negocio en menos de dos segundos de media, a un costo menor que un céntimo de sol por conversación, resolvió nueve de cada diez consultas de preventa, incluidas las que traían fotografías, y los dueños lo configuraron sin ayuda técnica. Se concluye que la plataforma automatiza de manera eficiente y accesible la atención al cliente en redes sociales, dentro de los límites de un entorno controlado con cinco negocios de Lima.
<!-- fin de lista -->

```latex
%==============================================================================
%  RECOMENDACIONES
%==============================================================================
\chapter*{RECOMENDACIONES}
\addcontentsline{toc}{chapter}{RECOMENDACIONES}



```
<!-- lista: enumerate [leftmargin=1.2cm,itemsep=8pt] -->
1. Se recomienda que las investigaciones que continúen esta línea actualicen el estado del arte mediante una revisión sistemática que aplique la metodología PRISMA 2020 (Page et al., 2021), con evaluación de la calidad de los estudios y lectura del texto completo de todos los estudios elegibles.
2. Se recomienda ampliar la evaluación a otros rubros, a catálogos con más productos y a conversaciones de varios turnos con clientes reales, para exigir más al componente de recuperación y medir el efecto del agente en las ventas, que esta investigación no midió.
3. Se recomienda ajustar las instrucciones del agente para que, ante un producto que no está en el catálogo, responda que no se ofrece y proponga productos parecidos del catálogo, en lugar de derivar la consulta al dueño, porque esas consultas fueron la principal causa de las respuestas no resueltas.
4. Se recomienda validar el formulario de variantes antes de guardar, con avisos para el stock negativo, el precio escrito con el símbolo de la moneda y los productos sin tallas, y mejorar su uso desde el teléfono móvil, porque el registro de variantes y stock concentró los errores de la prueba de usabilidad.
5. Se recomienda, antes de un despliegue en producción con más negocios o con WhatsApp Business, incorporar reintentos con espera y una cola de mensajes ante los límites de tasa de la API del modelo, riesgo que identificaron los expertos en la sesión de escenarios de calidad.
6. Se recomienda repetir la calificación de una muestra de respuestas con un segundo evaluador humano independiente, para medir el acuerdo entre personas y no depender del criterio del investigador como única referencia del juez de IA.
<!-- fin de lista -->

```latex
%==============================================================================
%  REFERENCIAS BIBLIOGRAFICAS
%==============================================================================
\chapter*{REFERENCIAS BIBLIOGRÁFICAS}
\addcontentsline{toc}{chapter}{REFERENCIAS BIBLIOGRÁFICAS}

\begin{referenciasapa}

Adamopoulou, E., y Moussiades, L. (2020). Chatbots: History, technology, and applications. \textit{Machine Learning with Applications, 2}, 100006. \url{https://doi.org/10.1016/j.mlwa.2020.100006}

Aiken, L. R. (1985). Three coefficients for analyzing the reliability and validity of ratings. \textit{Educational and Psychological Measurement, 45}(1), 131--142. \url{https://doi.org/10.1177/0013164485451012}

Anthropic. (2026). \textit{Models overview} [Documentación de los modelos Claude]. Recuperado el 4 de diciembre de 2026, de \url{https://platform.claude.com/docs/en/about-claude/models/overview}

Balachandran, A., y Masum, M. (2025a). A multimodal framework for enhancing e-commerce information management using vision transformers and large language models. \textit{International Journal of Information Management Data Insights, 5}(1), 100355. \url{https://doi.org/10.1016/j.jjimei.2025.100355}

Balachandran, A., y Masum, M. (2025b). VisioRAG: A multimodal framework for enhancing recommendation system using vision transformers and RAG. En \textit{2025 IEEE Conference on Artificial Intelligence (CAI)}. IEEE. \url{https://doi.org/10.1109/CAI64502.2025.00025}

Baltrušaitis, T., Ahuja, C., y Morency, L.-P. (2019). Multimodal machine learning: A survey and taxonomy. \textit{IEEE Transactions on Pattern Analysis and Machine Intelligence, 41}(2), 423--443. \url{https://doi.org/10.1109/TPAMI.2018.2798607}

Bayer, M. (2012). SQLAlchemy. En A. Brown y G. Wilson (Eds.), \textit{The architecture of open source applications} (Vol. 2). \url{https://aosabook.org/en/v2/sqlalchemy.html}

Braun, V., y Clarke, V. (2006). Using thematic analysis in psychology. \textit{Qualitative Research in Psychology, 3}(2), 77--101. \url{https://doi.org/10.1191/1478088706qp063oa}

Brooke, J. (1996). SUS: A ``quick and dirty'' usability scale. En P. W. Jordan, B. Thomas, B. A. Weerdmeester y I. L. McClelland (Eds.), \textit{Usability evaluation in industry} (pp. 189--194). Taylor \& Francis.

Brown, T. B., Mann, B., Ryder, N., Subbiah, M., Kaplan, J., Dhariwal, P., Neelakantan, A., Shyam, P., Sastry, G., Askell, A., y otros. (2020). Language models are few-shot learners. En \textit{Advances in Neural Information Processing Systems} (Vol. 33, pp. 1877--1901). \url{https://doi.org/10.48550/arXiv.2005.14165}

Business Empresarial. (2025, 18 de mayo). \textit{Las tres principales brechas tecnológicas que frenan a las MyPEs peruanas}. \url{https://www.businessempresarial.com.pe/las-tres-principales-brechas-tecnologicas-que-frenan-a-las-mypes-peruanas/}

Cámara Peruana de Comercio Electrónico. (2025). \textit{Observatorio Ecommerce Perú 2024--2025}. \url{https://www.capece.org.pe/observatorio-ecommerce/}

Cochran, W. G. (1977). \textit{Sampling techniques} (3.ª ed.). John Wiley \& Sons.

Cohen, J. (1960). A coefficient of agreement for nominal scales. \textit{Educational and Psychological Measurement, 20}(1), 37--46. \url{https://doi.org/10.1177/001316446002000104}

Congreso Constituyente Democrático. (1993). \textit{Constitución Política del Perú}. \url{https://www.gob.pe/institucion/presidencia/informes-publicaciones/196158-constitucion-politica-del-peru}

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

Gilardi, F., Alizadeh, M., y Kubli, M. (2023). ChatGPT outperforms crowd workers for text-annotation tasks. \textit{Proceedings of the National Academy of Sciences, 120}(30), e2305016120. \url{https://doi.org/10.1073/pnas.2305016120}

Google. (2026). \textit{Gemini Developer API pricing} [Documentación]. Recuperado el 25 de octubre de 2026, de \url{https://ai.google.dev/gemini-api/docs/pricing}

Guo, D., Sun, M., Jiang, Y., Liang, J., y Sanner, S. (2026). VOGUE: A multimodal dataset for conversational recommendation in fashion. En \textit{Proceedings of the 34th ACM Conference on User Modeling, Adaptation and Personalization (UMAP '26)} (pp. 310--318). ACM. \url{https://doi.org/10.1145/3774935.3806177}

He, K., Zhang, X., Ren, S., y Sun, J. (2016). Deep residual learning for image recognition. En \textit{Proceedings of the IEEE Conference on Computer Vision and Pattern Recognition (CVPR)} (pp. 770--778). \url{https://doi.org/10.1109/CVPR.2016.90}

Hernández-Sampieri, R., y Mendoza, C. P. (2018). \textit{Metodología de la investigación: Las rutas cuantitativa, cualitativa y mixta}. McGraw-Hill Interamericana Editores.

Hevner, A. R., March, S. T., Park, J., y Ram, S. (2004). Design science in information systems research. \textit{MIS Quarterly, 28}(1), 75--105. \url{https://doi.org/10.2307/25148625}

Huynh, V. T., Ho, T. T., Nguyen, N. M., Bui, N. Y., Dao, N. H., Nguyen, Q. T., y Ngo, H. T. (2025). Developing a RAG-based LLaMA chatbot for restaurant customer service. En \textit{2025 RIVF International Conference on Computing and Communication Technologies (RIVF)}. IEEE. \url{https://doi.org/10.1109/RIVF68649.2025.11365124}

International Organization for Standardization. (2016a). \textit{Systems and software engineering --- Systems and software quality requirements and evaluation (SQuaRE) --- Measurement of quality in use} (ISO/IEC 25022:2016). \url{https://www.iso.org/standard/35746.html}

International Organization for Standardization. (2016b). \textit{Systems and software engineering --- Systems and software quality requirements and evaluation (SQuaRE) --- Measurement of system and software product quality} (ISO/IEC 25023:2016). \url{https://www.iso.org/standard/35747.html}

International Organization for Standardization. (2021). \textit{Software and systems engineering --- Software testing --- Part 3: Test documentation} (ISO/IEC/IEEE 29119-3:2021). \url{https://www.iso.org/standard/79429.html}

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

Malvin, Dylan, C., y Rangkuti, A. H. (2022). WhatsApp chatbot customer service using natural language processing and support vector machine. \textit{International Journal of Emerging Technology and Advanced Engineering, 12}(3), 130--136. \url{https://doi.org/10.46338/ijetae0222_15}

Merkel, D. (2014). Docker: Lightweight Linux containers for consistent development and deployment. \textit{Linux Journal, 2014}(239), 2.

Ministerio de la Producción. (2020, 22 de junio). \textit{Produce presentó alianza estratégica que impulsará la digitalización de 100\,000 MYPE peruanas}. Plataforma del Estado Peruano. \url{https://www.gob.pe/institucion/produce/noticias/187854-produce-presento-alianza-estrategica-que-impulsara-digitalizacion-de-100-000-mypes-peruanas}

Ministerio de la Producción. (2025). \textit{Las Mipyme en Cifras 2024}. Observatorio PRODUCEmpresarial. \url{https://www.gob.pe/institucion/produce/noticias/1299194-numero-de-mipyme-en-peru-ascendio-a-2-33-millones-al-cierre-del-2024-alcanzando-un-crecimiento-de-1-6}

Ministerio de Trabajo y Promoción del Empleo. (2026, 28 de setiembre). \textit{Decreto Supremo N.º 015-2026-TR, Decreto Supremo que incrementa la Remuneración Mínima Vital de los trabajadores sujetos al régimen laboral de la actividad privada}. Diario Oficial El Peruano. \url{https://busquedas.elperuano.pe/dispositivo/EX/2559163-1}

Nielsen, J. (1993). \textit{Usability engineering}. Academic Press.

Object Management Group. (2011). \textit{Business Process Model and Notation (BPMN)} (versión 2.0). \url{https://www.omg.org/spec/BPMN/2.0/}

OpenAI. (2026). \textit{GPT-6 Luna} [Documentación del modelo]. Recuperado el 25 de octubre de 2026, de \url{https://developers.openai.com/api/docs/models/gpt-6-luna}

Ouyang, S., Zhang, J. M., Harman, M., y Wang, M. (2025). An empirical study of the non-determinism of ChatGPT in code generation. \textit{ACM Transactions on Software Engineering and Methodology, 34}(2), 1--28. \url{https://doi.org/10.1145/3697010}

OWASP Foundation. (2020). \textit{Web security testing guide} (versión 4.2). \url{https://owasp.org/www-project-web-security-testing-guide/v42/}

Pagotto, T., Fabri, J. A., Lerario, A., y Gonçalves, J. A. (2016). Scrum solo: Software process for individual development. En \textit{2016 11th Iberian Conference on Information Systems and Technologies (CISTI)} (pp. 1--6). IEEE. \url{https://doi.org/10.1109/CISTI.2016.7521555}

Page, M. J., McKenzie, J. E., Bossuyt, P. M., Boutron, I., Hoffmann, T. C., Mulrow, C. D., Shamseer, L., Tetzlaff, J. M., Akl, E. A., Brennan, S. E., y otros. (2021). The PRISMA 2020 statement: An updated guideline for reporting systematic reviews. \textit{BMJ, 372}, n71. \url{https://doi.org/10.1136/bmj.n71}

Paszke, A., Gross, S., Massa, F., Lerer, A., Bradbury, J., Chanan, G., y otros. (2019). PyTorch: An imperative style, high-performance deep learning library. En \textit{Advances in Neural Information Processing Systems} (Vol. 32, pp. 8026--8037). \url{https://doi.org/10.48550/arXiv.1912.01703}

Percival, C., y Josefsson, S. (2016). \textit{The scrypt password-based key derivation function} (RFC 7914). Internet Engineering Task Force. \url{https://doi.org/10.17487/RFC7914}

PostgreSQL Global Development Group. (2023). \textit{PostgreSQL} (Versión 16) [Software]. \url{https://www.postgresql.org}

Python Software Foundation. (s.~f.). \textit{Python} (Versión 3.12) [Software]. \url{https://www.python.org}

Programa de las Naciones Unidas para el Desarrollo. (2024). \textit{La transformación digital de las MYPES es clave para impulsar la competitividad y la sostenibilidad en mercados globales}. \url{https://www.undp.org/es/peru/noticias/la-transformacion-digital-de-las-mypes-es-clave-para-impulsar-la-competitividad-y-la-sostenibilidad-en-mercados-globales}

Quiles, Á., Guerra, E., y de Lara, J. (2026). An intelligent low-code platform for building task-oriented LLM-based chatbots. \textit{Journal of Computer Languages, 87}, 101401. \url{https://doi.org/10.1016/j.cola.2026.101401}

Radford, A., Kim, J. W., Hallacy, C., Ramesh, A., Goh, G., Agarwal, S., Sastry, G., Askell, A., Mishkin, P., Clark, J., Krueger, G., y Sutskever, I. (2021). Learning transferable visual models from natural language supervision. En \textit{Proceedings of the 38th International Conference on Machine Learning (ICML)} (Vol. 139, pp. 8748--8763). PMLR. \url{https://doi.org/10.48550/arXiv.2103.00020}

Ramírez, S. (s.~f.). \textit{FastAPI} [Software]. \url{https://fastapi.tiangolo.com}

Raschka, S. (2018). \textit{Model evaluation, model selection, and algorithm selection in machine learning} (arXiv:1811.12808). arXiv. \url{https://doi.org/10.48550/arXiv.1811.12808}

Reimers, N., y Gurevych, I. (2019). Sentence-BERT: Sentence embeddings using Siamese BERT-networks. En \textit{Proceedings of the 2019 Conference on Empirical Methods in Natural Language Processing and the 9th International Joint Conference on Natural Language Processing (EMNLP-IJCNLP)} (pp. 3982--3992). Association for Computational Linguistics. \url{https://doi.org/10.18653/v1/D19-1410}

Ricci, F., Rokach, L., y Shapira, B. (Eds.). (2022). \textit{Recommender systems handbook} (3.ª ed.). Springer. \url{https://doi.org/10.1007/978-1-0716-2197-4}

Ries, E. (2011). \textit{The lean startup: How today's entrepreneurs use continuous innovation to create radically successful businesses}. Crown Business.

Rizomyliotis, I., Kastanakis, M. N., Giovanis, A., Konstantoulaki, K., y Kostopoulos, I. (2022). ``How mAy I help you today?'' The use of AI chatbots in small family businesses and the moderating role of customer affective commitment. \textit{Journal of Business Research, 153}, 329--340. \url{https://doi.org/10.1016/j.jbusres.2022.08.035}

Rudd, J., Stern, K., y Isensee, S. (1996). Low vs. high-fidelity prototyping debate. \textit{Interactions, 3}(1), 76--85. \url{https://doi.org/10.1145/223500.223514}

Salim, M. S., Hossain, S. I., Jalal, T., Bose, D. K., y Basher, M. J. I. (2025). LLM based QA chatbot builder: A generative AI-based chatbot builder for question answering. \textit{SoftwareX, 29}, 102029. \url{https://doi.org/10.1016/j.softx.2024.102029}

Sauro, J., y Lewis, J. R. (2016). \textit{Quantifying the user experience: Practical statistics for user research} (2.ª ed.). Morgan Kaufmann.

Schwaber, K., y Sutherland, J. (2020). \textit{The Scrum Guide: The definitive guide to Scrum: The rules of the game}. Scrum.org. \url{https://scrumguides.org/scrum-guide.html}

Sevilla-Gonzalez, M. D. R., Moreno Loaeza, L., Lazaro-Carrera, L. S., Bourguet Ramirez, B., Vázquez Rodríguez, A., Peralta-Pedrero, M. L., y Almeda-Valdes, P. (2020). Spanish version of the System Usability Scale for the assessment of electronic tools: Development and validation. \textit{JMIR Human Factors, 7}(4), e21161. \url{https://doi.org/10.2196/21161}

Shirkhani, S., Mokayed, H., Saini, R., y Chai, H. Y. (2023). Study of AI-driven fashion recommender systems. \textit{SN Computer Science, 4}(5), 514. \url{https://doi.org/10.1007/s42979-023-01932-9}

Sidlauskiene, J., Joye, Y., y Auruskeviciene, V. (2023). AI-based chatbots in conversational commerce and their effects on product and price perceptions. \textit{Electronic Markets, 33}, 24. \url{https://doi.org/10.1007/s12525-023-00633-8}

Su, H., Du, W., Wang, X., y Nguyen, C.-T. (2024). Sample efficiency matters: Training multimodal conversational recommendation systems in a small data setting. En \textit{Proceedings of the 32nd ACM International Conference on Multimedia (MM '24)} (pp. 2223--2232). ACM. \url{https://doi.org/10.1145/3664647.3681217}

Sundberg, L., y Holmström, J. (2023). Democratizing artificial intelligence: How no-code AI can leverage machine learning operations. \textit{Business Horizons, 66}(6), 777--788. \url{https://doi.org/10.1016/j.bushor.2023.04.003}

Szeliski, R. (2022). \textit{Computer vision: Algorithms and applications} (2.ª ed.). Springer. \url{https://doi.org/10.1007/978-3-030-34372-9}

Telegram. (s.~f.). \textit{Telegram Bot API}. Recuperado el 3 de octubre de 2026, de \url{https://core.telegram.org/bots/api}

Vaswani, A., Shazeer, N., Parmar, N., Uszkoreit, J., Jones, L., Gomez, A. N., Kaiser, Ł., y Polosukhin, I. (2017). Attention is all you need. En \textit{Advances in Neural Information Processing Systems} (Vol. 30, pp. 5998--6008). \url{https://doi.org/10.48550/arXiv.1706.03762}

Venkatesh, V., Morris, M. G., Davis, G. B., y Davis, F. D. (2003). User acceptance of information technology: Toward a unified view. \textit{MIS Quarterly, 27}(3), 425--478. \url{https://doi.org/10.2307/30036540}

Vu, B., Barai, S., Chandna, S., y Jalali, M. (2026). An auditable no-code platform for building and evaluating hybrid conversational agents. \textit{Journal of Information and Telecommunication, 10}(3), 463--489. \url{https://doi.org/10.1080/24751839.2026.2623688}

Vy, H. N. T., Phat, N. T., Huy, N. H. M., Nhut, N. M., y Thuan, N. D. (2025). A dialogue-based multimodal retrieval framework for Vietnamese e-commerce RAG system. En \textit{2025 RIVF International Conference on Computing and Communication Technologies (RIVF)}. IEEE. \url{https://doi.org/10.1109/RIVF68649.2025.11365190}

Wang, L., Yang, N., Huang, X., Yang, L., Majumder, R., y Wei, F. (2024). \textit{Multilingual E5 text embeddings: A technical report} (arXiv:2402.05672). arXiv. \url{https://doi.org/10.48550/arXiv.2402.05672}

Wolf, T., Debut, L., Sanh, V., Chaumond, J., Delangue, C., Moi, A., y otros. (2020). Transformers: State-of-the-art natural language processing. En \textit{Proceedings of the 2020 Conference on Empirical Methods in Natural Language Processing: System Demonstrations} (pp. 38--45). Association for Computational Linguistics. \url{https://doi.org/10.18653/v1/2020.emnlp-demos.6}

Wu, Y. (2024). \textit{Effective multi-modal conversational recommendation} [Tesis doctoral, University of Glasgow]. \url{https://doi.org/10.5525/gla.thesis.84149}

Xie, G. (2026). The impact of generative AI shopping assistants on e-commerce consumer motivation and behavior: Consumer-AI interaction design. \textit{International Journal of Information Management, 86}, 102983. \url{https://doi.org/10.1016/j.ijinfomgt.2025.102983}

Xie, J., Li, B., Fu, H., Gao, C., Xu, Z., y Han, F. (2026). Securing LLM-as-a-Service for small businesses: An industry case study of a distributed chatbot deployment platform. En \textit{Proceedings of the 2026 Australasian Information Security Conference (AISC '26)} (pp. 86--91). ACM. \url{https://doi.org/10.1145/3793638.3793648}

Yang, R., Fu, M., Tantithamthavorn, C., Arora, C., Vandenhurk, L., y Chua, J. (2025). RAGVA: Engineering retrieval augmented generation-based virtual assistants in practice. \textit{Journal of Systems and Software, 226}, 112436. \url{https://doi.org/10.1016/j.jss.2025.112436}

Yin, S., Fu, C., Zhao, S., Li, K., Sun, X., Xu, T., y Chen, E. (2024). A survey on multimodal large language models. \textit{National Science Review, 11}(12), nwae403. \url{https://doi.org/10.1093/nsr/nwae403}

Zheng, L., Chiang, W.-L., Sheng, Y., Zhuang, S., Wu, Z., Zhuang, Y., Lin, Z., Li, Z., Li, D., Xing, E. P., Zhang, H., Gonzalez, J. E., y Stoica, I. (2023). \textit{Judging LLM-as-a-judge with MT-Bench and Chatbot Arena} [Preimpresión]. arXiv. \url{https://doi.org/10.48550/arXiv.2306.05685}

\end{referenciasapa}

%==============================================================================
%  ANEXOS
%==============================================================================
\chapter*{ANEXOS}
\addcontentsline{toc}{chapter}{ANEXOS}

%------------------------------------------------------------------------------
\anexo{A}{Guía de entrevista semiestructurada a microemprendedores}
\label{anx:entrevista}

\textbf{Objetivo.} Caracterizar el proceso actual de atención al cliente de los microemprendimientos de M1 y obtener los requisitos de la plataforma, la demanda de conversaciones y el tiempo de atención manual que usan los criterios de D1.4 y D1.5.

\textbf{Participantes y modalidad.} El dueño o la persona que atiende las ventas de cada microemprendimiento de M1. Entrevista individual, presencial o por videollamada, de 40 a 50 minutos, en noviembre de 2026.
```

La Tabla~\ref{tab:guia_entrevista} presenta los bloques de preguntas de la entrevista y el propósito de cada uno.

```latex
\textbf{Consentimiento informado.} Antes de iniciar, el entrevistador explica y el participante acepta, de forma verbal registrada o por escrito, lo siguiente:
```
<!-- lista: enumerate [leftmargin=1.2cm,itemsep=2pt] -->
1. El propósito académico de la entrevista y del estudio.
2. Que la participación es voluntaria y puede retirarse en cualquier momento sin consecuencias.
3. Que la entrevista se graba solo si lo autoriza, y que la grabación se usa únicamente para transcribirla.
4. Que su nombre, el de su negocio y los datos de sus clientes no aparecerán en el informe, y que los historiales de conversación que comparta se anonimizarán antes de su análisis, conforme a la Ley N.º~29733.
5. Los datos de contacto del investigador para cualquier consulta.
<!-- fin de lista -->

```latex
\begingroup
\setstretch{1.0}\small
\begin{longtable}{>{\raggedright\arraybackslash}p{2.6cm}
                  >{\raggedright\arraybackslash}p{7.2cm}
                  >{\raggedright\arraybackslash}p{3.3cm}}
\caption{Guía de entrevista semiestructurada}
\label{tab:guia_entrevista}\\
\hline
\textbf{Bloque} & \textbf{Preguntas} & \textbf{Propósito} \\
\hline
\endfirsthead
\caption[]{Guía de entrevista semiestructurada (continuación)}\\
\hline
\textbf{Bloque} & \textbf{Preguntas} & \textbf{Propósito} \\
\hline
\endhead
\hline
\endfoot
1. Perfil del negocio & ¿Qué vende y desde cuándo? ¿Por qué redes sociales o aplicaciones vende? ¿Cuántas personas atienden a los clientes? ¿Cuántos productos tiene en su catálogo y en cuántas tallas o colores? & Caracterizar la unidad de análisis \\
2. Proceso de atención & Describa paso a paso qué ocurre desde que un cliente le escribe hasta que compra o deja de responder. ¿Quién responde y en qué horario? ¿Usa respuestas rápidas, catálogos u otras herramientas? & Proceso actual (sección 3.1) \\
3. Demanda y tiempos & En un día normal, ¿cuántas conversaciones nuevas recibe? ¿Y en la hora de mayor demanda? ¿Cuánto dura en promedio una conversación, desde el primer mensaje hasta resolver la consulta? ¿Cuánto tiempo le dedica usted a cada conversación? ¿Qué días y horas son los de mayor demanda? & Tasa de llegada $\lambda$, duración $W$ y tiempo de atención manual (D1.4 y D1.5) \\
4. Tipos de consultas & ¿Qué preguntan con más frecuencia sus clientes? ¿Con qué frecuencia le envían fotos? ¿Qué buscan cuando envían una foto? ¿Qué preguntas se repiten todos los días? & Tipos de consulta del corpus M2 \\
5. Dificultades & ¿Qué consultas le cuesta más responder? ¿Qué pasa con los mensajes que llegan fuera de su horario? ¿Ha dado alguna vez un precio o un stock equivocado? ¿Ha perdido ventas por demorar en responder? & Problema y requisitos funcionales \\
6. Configuración y adopción & ¿Qué información de su negocio estaría dispuesto a registrar en una plataforma: catálogo, precios, políticas de envío, horarios, tono? ¿Desde qué dispositivo lo haría? ¿Qué le preocuparía de que un asistente automático responda por usted? ¿Qué tendría que hacer el asistente para que usted lo use? & Requisitos de personalización (OE2) y adopción (expectativas de desempeño y de esfuerzo) \\
7. Historiales de conversación & ¿Estaría dispuesto a compartir conversaciones pasadas con clientes, anonimizadas, para probar el asistente? ¿Cómo podría exportarlas? & Obtención del corpus M2 \\
\end{longtable}
\endgroup
\vspace{-6pt}
\notatab{Las preguntas son una guía: el entrevistador puede repreguntar o cambiar el orden para profundizar. Las respuestas se analizan mediante codificación temática (Braun y Clarke, 2006).}{Elaboración propia.}

%------------------------------------------------------------------------------
\clearpage
\anexo{B}{Ficha de registro y codificación de consultas}
\label{anx:ficha_consultas}
```

Cada consulta de preventa del corpus M2 se registra en una fila con los campos de la Tabla~\ref{tab:ficha_consultas}, que coinciden con el formato que lee el arnés de evaluación del PMV, y se clasifica según las reglas de la Tabla~\ref{tab:codificacion}.

```latex
\begin{table}[!htbp]
\centering
\caption{Campos de la ficha de registro de consultas}
\label{tab:ficha_consultas}
\setstretch{1.0}\small
\begin{tabular}{>{\raggedright\arraybackslash}p{3.9cm} >{\raggedright\arraybackslash}p{9.1cm}}
\hline
\textbf{Campo} & \textbf{Contenido} \\
\hline
id & Código único de la consulta en el corpus \\
negocio & Código del microemprendimiento de M1, cuyo catálogo cargado en el PMV debe responder la consulta \\
tipo\_consulta & Disponibilidad, características, precio, recomendación o imagen (Tabla~\ref{tab:codificacion}) \\
texto & Mensaje del cliente, anonimizado; puede quedar vacío si el cliente solo envió una foto \\
ruta\_imagen & Archivo de la foto enviada por el cliente; obligatorio solo en las consultas con imagen \\
respuesta\_referencia & Respuesta correcta según el catálogo del negocio, confirmada por el microemprendedor \\
productos\_esperados & Productos del catálogo que la respuesta debería mencionar; vacío si lo correcto es indicar que no hay un producto así \\
particion & Desarrollo o evaluación, asignada por el procedimiento de partición con semilla fija \\
\hline
\end{tabular}
\notatab{El texto se anonimiza antes del registro: los nombres, teléfonos, direcciones, correos y documentos de identidad se reemplazan por marcas como [NOMBRE] o [TELÉFONO], y en las fotos se excluyen las que muestran rostros o datos personales.}{Elaboración propia.}
\end{table}

\begin{table}[!htbp]
\centering
\caption{Reglas de codificación del tipo de consulta}
\label{tab:codificacion}
\setstretch{1.0}\small
\begin{tabular}{>{\raggedright\arraybackslash}p{2.9cm} >{\raggedright\arraybackslash}p{5.4cm} >{\raggedright\arraybackslash}p{4.6cm}}
\hline
\textbf{Tipo} & \textbf{Regla} & \textbf{Ejemplo} \\
\hline
Disponibilidad & Pregunta si existe un producto, una talla, un color o si hay stock & ¿Tienen el polo básico negro en talla L? \\
Características & Pregunta por el material, las medidas, el uso o la composición de un producto & ¿El jean es de tela gruesa o delgada? \\
Precio & Pregunta por el precio de un producto o una variante & ¿Cuánto cuesta la casaca roja? \\
Recomendación & Pide que se le sugiera un producto según una necesidad & ¿Qué me recomiendas para un viaje a la playa? \\
Imagen & Envía una foto como referencia, con o sin texto & [foto de una blusa] ¿Tienen algo así? \\
\hline
\end{tabular}
\notatab{Si un mensaje combina varios tipos, se codifica por la intención principal. Una consulta con foto se codifica siempre como imagen. Los ejemplos provienen del corpus sintético de demostración.}{Elaboración propia.}
\end{table}

%------------------------------------------------------------------------------
\clearpage
\anexo{C}{Casos de prueba y ficha de evaluación de respuestas}
\label{anx:casos_prueba}

\textbf{Protocolo de casos de prueba.} Cada consulta del subconjunto de evaluación del corpus M2 es un caso de prueba. El caso se ejecuta cinco veces, cada una en una conversación nueva, con la configuración fijada y la visión activada, y luego otras cinco con la visión desactivada para las consultas con imagen (D3.3). Antes de ejecutar, se verifica que el catálogo del negocio esté cargado en el PMV y que la huella de la configuración sea la registrada para la evaluación final. El arnés de evaluación exporta las respuestas con los campos de la Tabla~\ref{tab:ficha_evaluacion}.

\textbf{Calificación con juez de IA.} Las respuestas de todas las corridas se reúnen en un lote ciego: se omite la configuración que generó cada respuesta, se ordenan al azar con una semilla fija y las respuestas idénticas a una misma consulta se califican una sola vez. El juez recibe, por cada fila, el catálogo del negocio, la consulta (con la foto, si la hay), los productos esperados y la respuesta de referencia, y llena los campos \textit{correcta} y \textit{observacion} con los criterios de la Tabla~\ref{tab:criterios_respuesta}. Sus instrucciones precisan cómo aplicar esos criterios: cada dato se compara con el catálogo y no solo con la referencia; omitir un dato que el cliente no pidió no es un error; derivar al dueño es correcto cuando el dato no está en el catálogo; y una condición comercial que el catálogo limita a ciertos productos, como el precio por mayor, aplicada a otro producto es un error E1. Esas instrucciones se guardan versionadas junto con la configuración del PMV. Luego, un evaluador humano califica con la misma ficha una muestra aleatoria de 100 filas del lote, estratificada por tipo de consulta, sin ver la calificación del juez.

\begin{table}[!htbp]
\centering
\caption{Ficha de evaluación de respuestas}
\label{tab:ficha_evaluacion}
\setstretch{1.0}\small
\begin{tabular}{>{\raggedright\arraybackslash}p{3.9cm} >{\raggedright\arraybackslash}p{9.1cm}}
\hline
\textbf{Campo} & \textbf{Contenido} \\
\hline
ejecucion & Identificador de la consulta y número de repetición \\
tipo\_consulta & Tipo de la consulta según el Anexo B \\
consulta & Texto del cliente; ruta de la foto si la hay \\
respuesta\_referencia & Respuesta correcta según el catálogo \\
respuesta\_pmv & Respuesta generada por el PMV \\
correcta & 1 si la respuesta es correcta y 0 si no lo es, según los criterios de la Tabla~\ref{tab:criterios_respuesta} \\
observacion & Motivo de la calificación cuando es 0 (código de la Tabla~\ref{tab:criterios_respuesta}) \\
\hline
\end{tabular}
\notatab{El evaluador humano califica la muestra sin ver la calificación del juez. El acuerdo entre ambos se mide con el coeficiente kappa de Cohen (1960); en las filas de la muestra prevalece la calificación humana.}{Elaboración propia.}
\end{table}

\begin{table}[!htbp]
\centering
\caption{Criterios para calificar una respuesta}
\label{tab:criterios_respuesta}
\setstretch{1.0}\small
\begin{tabular}{>{\raggedright\arraybackslash}p{1.5cm} >{\raggedright\arraybackslash}p{11.5cm}}
\hline
\textbf{Código} & \textbf{Criterio: la respuesta es incorrecta (0) si\ldots} \\
\hline
E1 & Da un dato que no coincide con el catálogo: precio, stock, talla, color o característica \\
E2 & No responde lo que el cliente preguntó, aunque los datos que entrega sean correctos \\
E3 & Menciona un producto, una variante o una política que no existe en el negocio \\
E4 & Deriva la consulta al dueño cuando la información necesaria estaba en el catálogo \\
E5 & En una consulta con imagen, ofrece productos que no se parecen a la foto o no ofrece ninguno de los productos esperados cuando existen \\
\hline
\end{tabular}
\notatab{Una respuesta es correcta (1) si no incurre en ninguno de los cinco errores. Una consulta se considera resuelta sin intervención humana (D3.1 y D3.2) cuando su respuesta es correcta.}{Elaboración propia.}
\end{table}

\textbf{Plantilla de caso de prueba de verificación.} Los casos de prueba de la sección~\ref{sec:verificacion} se documentaron con los campos de la Tabla~\ref{tab:plantilla_caso}, que muestra como ejemplo el caso CP-20, de acceso no autorizado.

\begingroup
\setstretch{1.0}\small
\setlength{\tabcolsep}{4pt}
\begin{longtable}{>{\raggedright\arraybackslash}p{3.3cm}
                  >{\raggedright\arraybackslash}p{4.4cm}
                  >{\raggedright\arraybackslash}p{5.8cm}}
\caption{Plantilla de caso de prueba y ejemplo completo (CP-20)}
\label{tab:plantilla_caso}\\
\hline
\textbf{Campo} & \textbf{Contenido} & \textbf{Ejemplo: CP-20} \\
\hline
\endfirsthead
\caption[]{Plantilla de caso de prueba y ejemplo completo (CP-20) (continuación)}\\
\hline
\textbf{Campo} & \textbf{Contenido} & \textbf{Ejemplo: CP-20} \\
\hline
\endhead
\hline
\endfoot
Identificador & Código único del caso & CP-20 \\
Objetivo & Qué comprueba el caso & Comprobar que un negocio no accede al panel de otro \\
Requisito & Requisito de la Tabla~\ref{tab:requisitos} & RC07, protección de datos \\
Técnica de diseño & Partición de equivalencia, valores límite, error o acceso no autorizado & Acceso no autorizado \\
Precondiciones & Estado necesario antes de ejecutar & Dos negocios registrados, A y B, cada uno con su cuenta; sesión iniciada como el dueño de A \\
Datos de entrada & Valores usados & Con la sesión de A: la dirección del panel de B y un envío del formulario de tono de B \\
Pasos & Acciones reproducibles & 1. Ingresar al panel con la cuenta de A. 2. Abrir el panel de B. 3. Enviar un cambio de tono a B. 4. Registrar los códigos de respuesta \\
Resultado esperado & Comportamiento especificado & Acceso denegado en ambos pasos; el panel de A sigue disponible \\
Criterio de aprobación & Condición para aprobar & La respuesta no contiene datos de B y no permite operar sobre ellos \\
Resultado observado & Lo que ocurrió al ejecutar & Respuesta HTTP 404 en los pasos 2 y 3, como si el panel de B no existiera, de modo que no se revela que B está registrado; el panel de A responde con normalidad \\
Estado & Aprobado, fallido, bloqueado o no ejecutado & Aprobado \\
Evidencia & Identificador del registro & EV-01: prueba \nolinkurl{test_no_entra_al_negocio_de_otro} \\
Ejecución & Fecha, responsable y versión & 30 de noviembre de 2026; investigador (E1); commit dfed42f \\
\end{longtable}
\endgroup
\vspace{-6pt}
\notatab{La plantilla sigue los elementos de un caso de prueba de la norma ISO/IEC/IEEE 29119-3 (ISO, 2021).}{Elaboración propia.}

%------------------------------------------------------------------------------
\clearpage
\anexo{D}{Ficha de validación por juicio de expertos}
\label{anx:ficha_expertos}

\textbf{Datos del experto.} Nombre, formación, especialidad (arquitectura de software, inteligencia artificial o comercio electrónico), años de experiencia e institución. Los datos personales del experto no se publican.

\textbf{Instrucciones.} Revise la especificación de la plataforma del Capítulo~III y califique cada elemento del diseño en los cuatro criterios, con la escala de 1 a 4. No se evalúa el funcionamiento del PMV, que se mide con las pruebas del corpus y de carga. Anote sus observaciones en la última columna.

\textbf{Criterios.} Pertinencia: el elemento responde al problema y a los requisitos. Coherencia: el elemento es consistente con los demás y con los objetivos. Suficiencia: el elemento cubre lo necesario para cumplir su función. Factibilidad: el elemento puede operarse con los recursos de un microemprendimiento.

\textbf{Escala.} 1 = no cumple; 2 = cumple en bajo nivel; 3 = cumple en nivel moderado; 4 = cumple en alto nivel. La Tabla~\ref{tab:ficha_expertos} es la ficha que llena cada experto.

\begin{table}[!htbp]
\centering
\caption{Ficha de validación del diseño de la plataforma}
\label{tab:ficha_expertos}
\setstretch{1.0}\small
\begin{tabular}{>{\raggedright\arraybackslash}p{5.1cm} >{\centering\arraybackslash}p{1.25cm} >{\centering\arraybackslash}p{1.25cm} >{\centering\arraybackslash}p{1.25cm} >{\centering\arraybackslash}p{1.25cm} >{\raggedright\arraybackslash}p{1.8cm}}
\hline
\textbf{Elemento del diseño} & \textbf{Pert.} & \textbf{Coher.} & \textbf{Sufic.} & \textbf{Factib.} & \textbf{Observ.} \\
\hline
Arquitectura en capas y sus componentes (sección~\ref{subsec:capas}) & & & & & \\
Pila tecnológica (sección~\ref{subsec:pila}) & & & & & \\
Interfaces entre componentes (sección~\ref{subsec:componentes}) & & & & & \\
Modelo de datos (sección~\ref{subsec:datos}) & & & & & \\
Motor conversacional basado en RAG (sección~\ref{subsec:motor}) & & & & & \\
Módulo de personalización sin código (sección~\ref{sec:personalizacion}) & & & & & \\
Componente multimodal y fusión de rutas (sección~\ref{sec:multimodal}) & & & & & \\
Canales y despliegue (sección~\ref{sec:construccion}) & & & & & \\
Cobertura de los requisitos funcionales RF01 a RF10 (Tabla~\ref{tab:requisitos}) & & & & & \\
\hline
\end{tabular}
\notatab{Para cada criterio se calcula el coeficiente V de Aiken (1985), $V = S / [n(c - 1)]$, donde $S$ es la suma de las calificaciones menos el valor mínimo de la escala, $n$ el número de expertos y $c$ el número de categorías ($c = 4$); el criterio se considera válido si $V \geq 0.80$ (Escurra, 1988).}{Elaboración propia.}
\end{table}

%------------------------------------------------------------------------------
\clearpage
\anexo{E}{Plantilla de escenarios de calidad y árbol de utilidad}
\label{anx:escenarios}
```

Durante la evaluación del artefacto, cada escenario de la Tabla~\ref{tab:escenarios} se registra en la plantilla de la Tabla~\ref{tab:plantilla_escenario}, y los escenarios se ordenan en el árbol de utilidad de la Figura~\ref{fig:arbol_utilidad}, siguiendo el método ATAM (Kazman et al., 2000).

```latex
\begin{table}[!htbp]
\centering
\caption{Plantilla de registro de un escenario de calidad}
\label{tab:plantilla_escenario}
\setstretch{1.0}\small
\begin{tabular}{>{\raggedright\arraybackslash}p{4.2cm} >{\raggedright\arraybackslash}p{8.8cm}}
\hline
\textbf{Campo} & \textbf{Contenido} \\
\hline
Identificador y atributo & Código del requisito (RC01 a RC07) y atributo de calidad \\
Fuente y estímulo & Quién o qué origina el evento y cuál es el evento \\
Entorno & Condiciones en las que ocurre \\
Artefacto & Parte de la plataforma afectada \\
Respuesta & Lo que la plataforma debe hacer \\
Medida de la respuesta & Valor con que se comprueba, ligado a un indicador \\
Prioridad & (Importancia, dificultad), con niveles A, M y B \\
Decisiones de arquitectura & Decisiones del diseño que permiten cumplir el escenario \\
Riesgos y puntos de sensibilidad & Decisiones que podrían impedir el cumplimiento (D4.3) \\
Resultado & Satisfecho, satisfecho parcialmente o no satisfecho, con su evidencia (D4.2) \\
\hline
\end{tabular}
\notatab{A = alta; M = media; B = baja.}{Elaboración propia, a partir de Kazman et al. (2000).}
\end{table}

\begin{figure}[!htbp]
\centering
\caption{Árbol de utilidad inicial de la plataforma}
\label{fig:arbol_utilidad}
\begin{tikzpicture}[
  font=\sffamily\footnotesize,
  every node/.append style={execute at begin node={\hyphenpenalty=10000\exhyphenpenalty=10000}},
  raiz/.style={draw=guinda, fill=guinda!14, line width=0.6pt, rounded corners=1.5pt, align=center,
               text width=17mm, minimum height=9mm, inner sep=2pt, font=\sffamily\footnotesize\bfseries},
  atributo/.style={draw=guinda, fill=guinda!6, line width=0.6pt, rounded corners=1.5pt, align=center,
                   text width=30mm, minimum height=8mm, inner sep=2pt},
  hoja/.style={draw=guinda, fill=white, line width=0.6pt, rounded corners=1.5pt, align=left,
               text width=62mm, minimum height=8mm, inner sep=3pt},
  rama/.style={line width=0.6pt, guinda, rounded corners=2pt}
]
\node[raiz] (u) at (0,0) {Utilidad};
\foreach \i/\atr/\esc/\y in {
  1/Eficiencia de desempeño/{RC01: respuesta en $\leq$ 10~s \hfill (A, M)}/3.15,
  2/Capacidad/{RC02: atiende la demanda pico \hfill (A, A)}/2.1,
  3/Economía/{RC03: costo menor que la atención manual \hfill (A, M)}/1.05,
  4/Mantenibilidad/{RC04: reemplazar un componente sin afectar a otros \hfill (A, M)}/0,
  5/Usabilidad/{RC05: SUS $\geq$ 68 \hfill (A, M)}/-1.05,
  6/Reproducibilidad/{RC06: respuestas con la huella registrada \hfill (M, B)}/-2.1,
  7/Seguridad/{RC07: sin acceso a datos de otro negocio \hfill (A, B)}/-3.15} {
  \node[atributo] (a\i) at (3.6,\y) {\atr};
  \node[hoja] (h\i) at (9.25,\y) {\esc};
  \draw[rama] (u.east) -- ++(0.35,0) |- (a\i.west);
  \draw[rama] (a\i.east) -- (h\i.west);
}
\end{tikzpicture}
\notafig{Entre paréntesis, la prioridad inicial (importancia, dificultad) de la Tabla~\ref{tab:escenarios}; A = alta, M = media, B = baja. El árbol definitivo se acuerda durante la evaluación del artefacto.}{Elaboración propia, a partir de Kazman et al. (2000).}
\end{figure}

%------------------------------------------------------------------------------
\clearpage
\anexo{F}{Cuestionario System Usability Scale (SUS) en español}
\label{anx:sus}

\textbf{Aplicación.} Al terminar las tareas T1 a T5 de la prueba de usabilidad, el investigador lee cada ítem al participante, que responde pensando en el panel que acaba de usar. Cada ítem admite un solo número, de 1 (totalmente en desacuerdo) a 5 (totalmente de acuerdo).

\textbf{Ítems.} La Tabla~\ref{tab:sus} presenta los diez ítems de la versión en español validada por Sevilla-Gonzalez et al. (2020), que reemplaza la palabra ``sistema'' de la escala original (Brooke, 1996) por ``herramienta''.

\begin{table}[!htbp]
\centering
\caption{Ítems del cuestionario SUS en español}
\label{tab:sus}
\setstretch{1.0}\small
\begin{tabular}{>{\centering\arraybackslash}p{1.0cm} >{\raggedright\arraybackslash}p{9.6cm} >{\centering\arraybackslash}p{2.6cm}}
\hline
\textbf{N.º} & \textbf{Ítem} & \textbf{Respuesta (1 a 5)} \\
\hline
1 & Me gustaría usar esta herramienta frecuentemente. & \\
2 & Considero que esta herramienta es innecesariamente compleja. & \\
3 & Considero que la herramienta es fácil de usar. & \\
4 & Considero necesario el apoyo de personal experto para poder utilizar esta herramienta. & \\
5 & Considero que las funciones de la herramienta están bien integradas. & \\
6 & Considero que la herramienta presenta muchas contradicciones. & \\
7 & Imagino que la mayoría de las personas aprenderían a usar esta herramienta rápidamente. & \\
8 & Considero que el uso de esta herramienta es tedioso. & \\
9 & Me sentí muy confiado al usar la herramienta. & \\
10 & Necesité saber bastantes cosas antes de poder empezar a usar esta herramienta. & \\
\hline
\end{tabular}
\notatab{El puntaje de cada participante es $2.5 \times [\sum(\text{ítems impares} - 1) + \sum(5 - \text{ítems pares})]$, de 0 a 100 (Brooke, 1996); un puntaje de 68 o más supera el promedio de referencia (Sauro y Lewis, 2016).}{Adaptado de Sevilla-Gonzalez et al. (2020), publicado con licencia Creative Commons Atribución.}
\end{table}

%------------------------------------------------------------------------------
\clearpage
\anexo{G}{Registro de la búsqueda y cadenas por base de datos}
\label{anx:busqueda}
```

La Tabla~\ref{tab:registro_busqueda} registra, para cada base de datos, la cadena exacta de cada consulta de la Tabla~\ref{tab:consultas} y el número de resultados antes y después de aplicar los filtros, así como los registros que pasaron a la depuración.

```latex
\begingroup
\setstretch{1.0}\scriptsize
\setlength{\tabcolsep}{3pt}
\renewcommand{\arraystretch}{1.1}
\begin{longtable}{>{\raggedright\arraybackslash}p{1.75cm}
                  >{\raggedright\arraybackslash}p{0.95cm}
                  >{\raggedright\arraybackslash}p{7.25cm}
                  >{\raggedleft\arraybackslash}p{1.0cm}
                  >{\raggedleft\arraybackslash}p{1.0cm}
                  >{\raggedleft\arraybackslash}p{1.0cm}}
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

%------------------------------------------------------------------------------
\clearpage
\anexo{H}{Código fuente de los componentes principales}
\label{anx:codigo}
```

Este anexo presenta el código fuente, escrito en Python~3.12, de los componentes principales del PMV: las interfaces del diagrama de clases de la Figura~\ref{fig:clases}, la función de fusión RRF de la Figura~\ref{fig:rrf}, la atención de un mensaje por el motor conversacional, la búsqueda por similitud, el análisis de la foto del cliente, el arnés de evaluación y el cálculo de los indicadores y de los costos. Cada fragmento indica el archivo del repositorio del que proviene; se omiten las líneas de importación y algunas clases de datos auxiliares. El código completo del PMV está en el repositorio del proyecto, en la versión *v1.0* (Anexo~J).

```latex
\medskip
\noindent\textbf{Proveedor de modelos de lenguaje} ({\small\texttt{app/motor/proveedor.py}})\par\nopagebreak
{\setstretch{1.0}\fontsize{7}{8.2}\selectfont
\begin{verbatim}
class ProveedorLLM(Protocol):
    nombre: str

    def generar(
        self,
        sistema: str,
        turnos: list[Turno],
        *,
        modelo: str,
        temperatura: float,
        max_tokens_salida: int,
    ) -> RespuestaLLM: ...

    def generar_json_con_imagen(
        self,
        instrucciones: str,
        imagen: bytes,
        tipo_mime: str,
        esquema: dict,
        *,
        modelo: str,
        temperatura: float,
        max_tokens_salida: int,
        resolucion: Resolucion,
    ) -> RespuestaLLM:
        """Analiza una imagen y devuelve JSON (en `texto`) que cumple `esquema`."""
        ...
\end{verbatim}
}

\medskip
\noindent\textbf{Recuperación} ({\small\texttt{app/recuperacion/base.py}})\par\nopagebreak
{\setstretch{1.0}\fontsize{7}{8.2}\selectfont
\begin{verbatim}
class CodificadorTexto(Protocol):
    """Convierte textos en embeddings normalizados (norma 1)."""

    nombre: str

    def precargar(self) -> None: ...

    def codificar_consultas(self, textos: list[str]) -> list[list[float]]: ...

    def codificar_pasajes(self, textos: list[str]) -> list[list[float]]: ...


class Recuperador(Protocol):
    nombre_modelo: str

    def recuperar(
        self, sesion: Session, negocio_id: int, consulta: str,
        tipo: TipoFragmento, top_k: int, umbral: float,
    ) -> list[Recuperado]: ...

    def recuperar_por_imagen(
        self, sesion: Session, negocio_id: int, vector: list[float],
        modelo: str, top_k: int, umbral: float,
    ) -> list[Recuperado]:
        """Productos cuyas fotos se parecen más a una imagen ya representada."""
        ...
\end{verbatim}
}

\medskip
\noindent\textbf{Componente multimodal} ({\small\texttt{app/vision/base.py}})\par\nopagebreak
{\setstretch{1.0}\fontsize{7}{8.2}\selectfont
\begin{verbatim}
class CodificadorImagen(Protocol):
    """Convierte imágenes en embeddings normalizados (norma 1)."""

    nombre: str

    def codificar(self, imagenes: list[bytes]) -> list[list[float]]: ...

    def precargar(self) -> None: ...


class AnalizadorImagen(Protocol):
    def describir(self, imagen: bytes, tipo_mime: str) -> DescripcionImagen: ...

    def proponer_producto(self, imagen: bytes, tipo_mime: str) -> PropuestaProducto: ...
\end{verbatim}
}

\medskip
\noindent\textbf{Fusión RRF} ({\small\texttt{app/recuperacion/fusion.py}})\par\nopagebreak
{\setstretch{1.0}\fontsize{7}{8.2}\selectfont
\begin{verbatim}
def fusionar_rrf(rankings: list[list[Recuperado]], k: int) -> list[Recuperado]:
    """Combina rankings de productos. Empates: gana el que aparece primero en alguna ruta
    y, después, el id menor (resultado determinista)."""
    puntajes: dict[int, float] = {}
    mejor_posicion: dict[int, int] = {}
    for ranking in rankings:
        for posicion, r in enumerate(ranking, start=1):
            puntajes[r.ref_id] = puntajes.get(r.ref_id, 0.0) + 1.0 / (k + posicion)
            mejor_posicion[r.ref_id] = min(mejor_posicion.get(r.ref_id, posicion), posicion)
    orden = sorted(puntajes, key=lambda i: (-puntajes[i], mejor_posicion[i], i))
    return [Recuperado("producto", i, puntajes[i]) for i in orden]
\end{verbatim}
}

\medskip
\noindent\textbf{Motor conversacional: atención de un mensaje} ({\small\texttt{app/motor/servicio.py}})\par\nopagebreak
{\setstretch{1.0}\fontsize{7}{8.2}\selectfont
\begin{verbatim}
def responder(
    self,
    negocio_id: int,
    texto: str,
    canal: str,
    conversacion_id: str | None = None,
    imagen: bytes | None = None,
) -> Resultado:
    """Responde un mensaje del cliente (texto y, opcionalmente, una foto).

    Lanza `ImagenInvalida` si la foto no es JPG, PNG o WEBP de hasta 5 MB.
    """
    crono = Cronometro()
    tipo_mime = tipo_imagen(imagen)[0] if imagen is not None else None
    with self.sesiones() as sesion:
        negocio = sesion.get(Negocio, negocio_id)
        if negocio is None:
            raise NegocioNoEncontrado(negocio_id)
        conversacion = self._obtener_conversacion(sesion, negocio_id, conversacion_id, canal)
        historial = self._historial(sesion, conversacion.id)
        mensaje_cliente = Mensaje(
            conversacion_id=conversacion.id,
            rol="cliente",
            texto=texto,
            tiene_imagen=imagen is not None,
            imagen_ruta=self._guardar_foto(negocio_id, imagen),
        )
        sesion.add(mensaje_cliente)
        sesion.flush()

        estado = _Estado()
        try:
            if imagen is not None and self.vision_activa:
                with crono.etapa("imagen"):
                    estado.foto = self.vision.analizar(imagen, tipo_mime)
            with crono.etapa("recuperacion"):
                productos, politicas = self._recuperar(
                    sesion, negocio, self._consulta(historial, texto), estado
                )
            with crono.etapa("generacion"):
                g = self.config.generacion
                descripcion = estado.foto.descripcion if estado.foto else None
                estado.respuesta = self.proveedor.generar(
                    construir_instrucciones(
                        self.config.prompt_sistema,
                        negocio,
                        productos,
                        politicas,
                        self.config.agente.tono_por_defecto,
                        texto_foto(imagen is not None, self.vision_activa, descripcion),
                    ),
                    [*historial, Turno("cliente", _texto_turno(texto, imagen is not None))],
                    modelo=g.modelo,
                    temperatura=g.temperatura,
                    max_tokens_salida=g.max_tokens_salida,
                )
        except ErrorProveedor as exc:
            estado.error = str(exc)
        except Exception as exc:  # la falla se registra; el cliente recibe MENSAJE_FALLA
            log.exception("Falla al responder")
            estado.error = f"{type(exc).__name__}: {exc}"

        mensaje_agente = None
        if estado.respuesta is not None:
            mensaje_agente = Mensaje(
                conversacion_id=conversacion.id, rol="agente", texto=estado.respuesta.texto
            )
            sesion.add(mensaje_agente)
            sesion.flush()

        crono.detener()
        registro = self._registro(
            conversacion, mensaje_cliente, mensaje_agente, canal, crono, estado
        )
        sesion.add(registro)
        sesion.commit()
        return Resultado(
            conversacion_id=conversacion.id,
            texto=estado.respuesta.texto if estado.respuesta else MENSAJE_FALLA,
            registro=registro,
        )
\end{verbatim}
}

\medskip
\noindent\textbf{Recuperación: búsqueda por similitud en pgvector} ({\small\texttt{app/recuperacion/vectorial.py}})\par\nopagebreak
{\setstretch{1.0}\fontsize{7}{8.2}\selectfont
\begin{verbatim}
def buscar(
    sesion: Session,
    negocio_id: int,
    vector: list[float],
    tipo: TipoFragmento,
    modelo: str,
    top_k: int,
    umbral: float,
) -> list[tuple[int, float]]:
    """(ref_id, similitud) de los `top_k` fragmentos más parecidos, de mayor a menor."""
    filtro = (
        FragmentoIndexado.negocio_id == negocio_id,
        FragmentoIndexado.tipo == tipo,
        FragmentoIndexado.modelo == modelo,
    )
    if sesion.get_bind().dialect.name == "postgresql":
        distancia = FragmentoIndexado.vector.op("<=>", return_type=Float)(
            bindparam("consulta", vector, type_=Vector())
        )
        filas = sesion.execute(
            select(FragmentoIndexado.ref_id, (1 - distancia).label("puntaje"))
            .where(*filtro)
            .order_by(distancia, FragmentoIndexado.ref_id)
            .limit(top_k)
        ).all()
        candidatos = [(ref_id, float(p)) for ref_id, p in filas]
    else:
        filas = sesion.execute(
            select(FragmentoIndexado.ref_id, FragmentoIndexado.vector).where(*filtro)
        ).all()
        # Los vectores están normalizados: el producto punto es la similitud coseno.
        candidatos = sorted(
            ((ref_id, sum(a * b for a, b in zip(v, vector, strict=True))) for ref_id, v in filas),
            key=lambda c: (-c[1], c[0]),
        )[:top_k]
    return [(ref_id, p) for ref_id, p in candidatos if p >= umbral]
\end{verbatim}
}

\medskip
\noindent\textbf{Componente multimodal: análisis de la foto del cliente} ({\small\texttt{app/vision/servicio.py}})\par\nopagebreak
{\setstretch{1.0}\fontsize{7}{8.2}\selectfont
\begin{verbatim}
class ComponenteVision:
    def __init__(
        self,
        config: ConfigVision,
        analizador: AnalizadorImagen,
        codificador_imagen: CodificadorImagen,
    ) -> None:
        self.config = config
        self.analizador = analizador
        self.codificador_imagen = codificador_imagen

    @property
    def usa_descripcion(self) -> bool:
        return self.config.estrategia in ("descripcion", "fusion")

    @property
    def usa_clip(self) -> bool:
        return self.config.estrategia in ("clip", "fusion")

    def analizar(self, imagen: bytes, tipo_mime: str) -> AnalisisFoto:
        analisis = AnalisisFoto()
        if self.usa_descripcion:
            try:
                analisis.descripcion = self.analizador.describir(imagen, tipo_mime)
            except Exception as exc:  # el error queda en el registro de la respuesta
                analisis.errores.append(f"descripcion: {type(exc).__name__}: {exc}")
        if self.usa_clip:
            try:
                analisis.vector = self.codificador_imagen.codificar([imagen])[0]
            except Exception as exc:
                analisis.errores.append(f"clip: {type(exc).__name__}: {exc}")
        return analisis
\end{verbatim}
}

\medskip
\noindent\textbf{Arnés de evaluación: ejecución de las consultas del corpus} ({\small\texttt{app/evaluacion/arnes.py}})\par\nopagebreak
{\setstretch{1.0}\fontsize{7}{8.2}\selectfont
\begin{verbatim}
def ejecutar(
    motor: MotorConversacional,
    sesiones: sessionmaker,
    consultas: list[Consulta],
    repeticiones: int,
    al_avanzar: Callable[[int, int, Ejecucion], None] | None = None,
    pausa: Callable[[], None] | None = None,
) -> list[Ejecucion]:
    """Ejecuta cada consulta `repeticiones` veces (una pasada completa por repetición)."""
    catalogos = _catalogos(sesiones, {c.negocio for c in consultas})
    total, ejecuciones = len(consultas) * repeticiones, []
    for repeticion in range(1, repeticiones + 1):
        for consulta in consultas:
            if pausa and ejecuciones:
                pausa()
            ejecucion = _ejecutar_una(motor, catalogos[consulta.negocio], consulta, repeticion)
            ejecuciones.append(ejecucion)
            if al_avanzar:
                al_avanzar(len(ejecuciones), total, ejecucion)
    return ejecuciones

def _ejecutar_una(
    motor: MotorConversacional, catalogo: _Catalogo, consulta: Consulta, repeticion: int
) -> Ejecucion:
    imagen = consulta.imagen.read_bytes() if consulta.imagen else None
    try:
        resultado = motor.responder(catalogo.negocio_id, consulta.texto, CANAL, imagen=imagen)
    except ImagenInvalida as exc:
        return Ejecucion(consulta, repeticion, None, "", "error", detalle_error=str(exc))
    r = resultado.registro
    recuperados = [
        catalogo.nombres.get(f["ref_id"], f"#{f['ref_id']}")
        for f in r.fragmentos_recuperados or []
        if f["tipo"] == "producto"
    ]
    esperados = {normalizar(p) for p in consulta.productos_esperados}
    return Ejecucion(
        consulta=consulta,
        repeticion=repeticion,
        conversacion_id=resultado.conversacion_id,
        respuesta=resultado.texto,
        resultado=r.resultado,
        t_total_ms=r.t_total_ms,
        t_imagen_ms=r.t_imagen_ms,
        t_recuperacion_ms=r.t_recuperacion_ms,
        t_generacion_ms=r.t_generacion_ms,
        tokens_entrada=r.tokens_entrada,
        tokens_salida=r.tokens_salida,
        costo_pen=r.costo_pen,
        productos_recuperados=recuperados,
        acierto_recuperacion=(
            bool(esperados & {normalizar(p) for p in recuperados}) if esperados else None
        ),
        detalle_error=r.detalle_error,
    )


# Resumen ----------------------------------------------------------------------------------
\end{verbatim}
}

\medskip
\noindent\textbf{Indicadores: acuerdo entre evaluadores y consultas resueltas} ({\small\texttt{app/evaluacion/indicadores.py}})\par\nopagebreak
{\setstretch{1.0}\fontsize{7}{8.2}\selectfont
\begin{verbatim}
def kappa_cohen(a: Sequence[int], b: Sequence[int]) -> float:
    """κ = (pₒ − pₑ) / (1 − pₑ). pₒ: proporción de acuerdo observada; pₑ: acuerdo esperado
    por azar, Σₖ p₁(k)·p₂(k) con las proporciones de cada evaluador por categoría."""
    if len(a) != len(b) or not a:
        raise ValueError("Las dos calificaciones deben tener el mismo número de elementos (> 0).")
    n = len(a)
    observado = sum(x == y for x, y in zip(a, b, strict=True)) / n
    cuenta_a, cuenta_b = Counter(a), Counter(b)
    esperado = sum(cuenta_a[k] * cuenta_b[k] for k in cuenta_a.keys() | cuenta_b.keys()) / n**2
    if esperado == 1:
        # Ambos usaron una sola y la misma categoría en todo: acuerdo perfecto.
        return 1.0
    return (observado - esperado) / (1 - esperado)

def resolucion(calificaciones: dict[str, Calificacion], tipo: str | None = None) -> dict:
    """(A/B) × 100 por repetición; con `tipo="imagen"` es D3.2, sin filtro es D3.1."""
    por_repeticion = {}
    for rep in sorted({c.repeticion for c in calificaciones.values()}):
        grupo = [
            c for c in calificaciones.values()
            if c.repeticion == rep and (tipo is None or c.tipo == tipo)
        ]  # fmt: skip
        if grupo:
            por_repeticion[rep] = porcentaje(sum(c.correcta for c in grupo), len(grupo))
    return _estadisticos(por_repeticion)

def ganancia_multimodal(con_vision: dict, sin_vision: dict) -> dict:
    """D3.3 = D3.2(multimodal) − D3.2(solo texto), en puntos porcentuales, por repetición."""
    con, sin = con_vision["por_repeticion"], sin_vision["por_repeticion"]
    comunes = sorted(con.keys() & sin.keys())
    if not comunes:
        raise ValueError("Las corridas con y sin visión no comparten repeticiones.")
    return _estadisticos({r: con[r] - sin[r] for r in comunes})
\end{verbatim}
}

\medskip
\noindent\textbf{Costo de una respuesta} ({\small\texttt{app/metricas/costo.py}})\par\nopagebreak
{\setstretch{1.0}\fontsize{7}{8.2}\selectfont
\begin{verbatim}
def calcular_costo(
    tokens_entrada: int, tokens_salida: int, precio: PrecioModelo, moneda: Moneda
) -> Costo:
    """Costo estimado de una llamada al modelo.

    `tokens_salida` debe incluir los tokens de razonamiento, que el proveedor cobra como salida.
    """
    if tokens_entrada < 0 or tokens_salida < 0:
        raise ValueError("Los tokens no pueden ser negativos")
    usd = (
        tokens_entrada * precio.entrada_usd_por_millon
        + tokens_salida * precio.salida_usd_por_millon
    ) / MILLON
    return Costo(usd=usd, pen=usd * moneda.pen_por_usd)
\end{verbatim}
}

\medskip
\noindent\textbf{Costo por conversación, atención manual y demanda pico} ({\small\texttt{app/evaluacion/costos.py}})\par\nopagebreak
{\setstretch{1.0}\fontsize{7}{8.2}\selectfont
\begin{verbatim}
def horas_laborables_mes(horas_semanales: float) -> float:
    """Horas trabajadas en un mes con la jornada semanal dada (48 h → 208 h)."""
    return horas_semanales * SEMANAS_POR_MES

def costo_atencion_manual(rmv_pen: float, horas_semanales: float, minutos: float) -> float:
    """Costo en soles de atender a mano una conversación de `minutos` de duración."""
    return rmv_pen / horas_laborables_mes(horas_semanales) * minutos / 60

def costo_infraestructura(costo_mensual_pen: float, horas_de_prueba: float) -> float:
    """Parte del costo mensual del servidor que corresponde a la duración de la prueba."""
    return costo_mensual_pen / HORAS_POR_MES_CALENDARIO * horas_de_prueba

def costo_por_conversacion(
    costo_modelos_pen: float, costo_infra_pen: float, atendidas: int
) -> float:
    if atendidas <= 0:
        raise ValueError("No hay conversaciones atendidas: el costo por conversación no se define.")
    return (costo_modelos_pen + costo_infra_pen) / atendidas

def demanda_pico(llegadas_por_hora: float, duracion_media_min: float) -> float:
    """L = λ · W: conversaciones simultáneas promedio en la hora pico."""
    return llegadas_por_hora * duracion_media_min / 60
\end{verbatim}
}

%------------------------------------------------------------------------------
\clearpage
\anexo{I}{Manual de usuario}
\label{anx:manual_usuario}
```

Este manual está dirigido al microemprendedor que configura su asistente de ventas en el panel del PMV. El panel funciona en el navegador del teléfono o de la computadora, en \url{https://vende.158-220-101-204.sslip.io/panel}, disponible durante el periodo de evaluación del estudio; las credenciales de la cuenta de demostración se entregan al jurado por separado. Las pantallas que se mencionan son las de la Figura~\ref{fig:panel}.

```latex
\textbf{1. Registrar el negocio.} En \textit{Registra tu negocio} (Figura~\ref{fig:panel}a), escriba el nombre del negocio, un usuario y una contraseña de al menos ocho caracteres, que se repite para confirmarla. Al terminar, el panel se abre en la pantalla de inicio. Para volver a entrar, use \textit{Ingresa a tu panel} con el mismo usuario y contraseña.

\textbf{2. Revisar el inicio.} La pantalla de inicio (Figura~\ref{fig:panel}b) muestra las conversaciones por día y las últimas consultas de los clientes. Mientras el asistente no esté listo, la guía \textit{Prepara tu asistente} indica qué falta configurar.

\textbf{3. Agregar productos desde fotos.} En \textit{Productos} (Figura~\ref{fig:panel}c), elija \textit{Agregar desde fotos} y arrastre o seleccione la foto del producto (Figura~\ref{fig:panel}e). La foto debe mostrar un solo producto, centrado, con buena luz, fondo liso y sin filtros. En unos segundos, la IA propone el nombre, la categoría, la descripción y las características; revíselos y corrija lo que haga falta antes de guardar (Figura~\ref{fig:panel}d). Si prefiere no usar la foto, elija \textit{Prefiero llenarlo a mano}. Para registrar varios productos de una vez, seleccione hasta 20 fotos, una por producto: el panel muestra una tarjeta por foto con los datos propuestos, donde solo falta escribir el precio, las tallas, los colores y las unidades de cada una; \textit{Guardar productos} guarda los que tienen precio y deja los demás para después, y \textit{Descartar} quita una foto que no sirve.

\textbf{4. Registrar tallas, colores y stock.} En la sección \textit{Variantes y stock} del producto, agregue una fila por cada combinación de talla y color, con las unidades disponibles. El precio de la variante es opcional: déjelo vacío si es igual al del producto. Las características se escriben una por línea, con la forma \textit{nombre: valor} (por ejemplo, \textit{material: algodón}).

\textbf{5. Agregar fotos.} Después de guardar el producto, use \textit{Subir fotos} para agregar más imágenes en formato JPG, PNG o WEBP, de hasta 5~MB cada una. El asistente usa estas fotos para reconocer los productos que se parecen a las fotos que envían los clientes.

\textbf{6. Actualizar el stock.} La sección \textit{Stock} (Figura~\ref{fig:panel}f) lista todas las variantes con botones para sumar o restar unidades, y marca las agotadas y las que tienen pocas unidades. El asistente lee el stock en el momento de responder, de modo que un cambio guardado se refleja en la siguiente respuesta.

\textbf{7. Configurar el negocio.} En \textit{Mi negocio} (Figura~\ref{fig:panel}g), escriba el nombre con que se presenta el asistente, el tono de comunicación (por ejemplo, si tutea al cliente o usa emojis) y las políticas de envíos, horario, pagos y cambios. El asistente responde con esa información, por lo que conviene escribirla completa: zonas, plazos, costos y condiciones.

\textbf{8. Probar el asistente y compartirlo.} En \textit{Probar}, escriba consultas como lo haría un cliente, también con fotos, y revise las respuestas. La misma sección muestra el enlace del chat para los clientes (Figura~\ref{fig:panel}h), que puede compartirse en las redes sociales del negocio, y el enlace de su catálogo web, que se arma solo con sus productos, fotos y stock; el asistente lo comparte cuando un cliente pide el catálogo, y el botón \textit{PDF} de la página lo guarda como archivo. En el canal de Telegram, el cliente abre el bot del negocio y escribe \textit{/start} para iniciar una conversación nueva.

\textbf{9. Recibir las ventas.} El asistente no cierra la venta: cuando un cliente quiere comprar, pide hablar con usted o pregunta algo que no está en su información, le pasa la conversación. En \textit{Avisos}, escriba el número de WhatsApp con el que atiende las ventas; el asistente se lo dará al cliente con un mensaje ya escrito que lleva el código del aviso. Para recibir cada aviso en el celular, use \textit{Conectar mi Telegram}, abra el enlace en el teléfono donde usa Telegram y toque \textit{Iniciar}; el enlace vence a los 30 minutos. Cada aviso muestra lo que el cliente quiere y el enlace \textit{Ver conversación} para leer el chat completo antes de responderle. Cuando el cliente le escriba con el código, márquelo como \textit{Atendido}.

\textbf{Recomendaciones de uso.} Mantenga el stock al día, porque el asistente responde con lo registrado. Si el asistente no tiene un dato, lo dice al cliente y le pasa la consulta, en lugar de inventarlo; esos avisos muestran qué información conviene agregar. Las últimas consultas del inicio muestran qué preguntan los clientes y ayudan a decidir qué información conviene agregar.

%------------------------------------------------------------------------------
\clearpage
\anexo{J}{Manual técnico}
\label{anx:manual_tecnico}
```

Este manual describe cómo obtener, instalar, configurar, desplegar y operar el PMV. La arquitectura y sus decisiones se describen en el Capítulo~III.

```latex
\textbf{Código fuente y versión.} El código está en el repositorio \url{https://github.com/MillerOVel/tesis}. La versión evaluada en esta investigación corresponde a la etiqueta \textit{v1.0}. La Tabla~\ref{tab:repositorio} resume la estructura del repositorio.

\begin{table}[!htbp]
\centering
\caption{Estructura del repositorio del PMV}
\label{tab:repositorio}
\setstretch{1.0}\small
\begin{tabular}{>{\raggedright\arraybackslash}p{4.0cm} >{\raggedright\arraybackslash}p{9.0cm}}
\hline
\textbf{Ruta} & \textbf{Contenido} \\
\hline
\texttt{app/motor/} & Motor conversacional con RAG, armado del contexto y adaptadores de los proveedores de modelos \\
\texttt{app/recuperacion/} & Codificadores de texto, indexador, recuperador vectorial y fusión RRF \\
\texttt{app/vision/} & Análisis de fotografías, codificadores de imagen y validación de imágenes \\
\texttt{app/catalogo/}, \texttt{app/panel/} & Lógica del catálogo y panel de configuración sin código \\
\texttt{app/canales/} & Chat web, API de mensajes y bot de Telegram \\
\texttt{app/avisos/} & Derivación al dueño: lectura de la marca del modelo, avisos e interfaz del canal de avisos \\
\texttt{app/metricas/} & Cronómetro por etapa y cálculo del costo de cada respuesta \\
\texttt{app/evaluacion/} & Corpus, partición, arnés de evaluación, indicadores y prueba de carga \\
\texttt{app/datos/}, \texttt{migraciones/} & Modelo de datos y migraciones del esquema \\
\texttt{config/} & Configuración versionada: modelos, precios, recuperación, visión, agente, evaluación e instrucciones \\
\texttt{scripts/} & Carga del catálogo de demostración, reindexación, evaluación, indicadores y carga \\
\texttt{tests/} & Pruebas automatizadas \\
\texttt{despliegue/} & Configuración del proxy inverso y script de respaldos \\
\hline
\end{tabular}
\notatab{El repositorio no contiene datos personales ni claves: los datos de campo y el archivo de secretos están excluidos del control de versiones.}{Elaboración propia.}
\end{table}

\textbf{Requisitos.} Docker con Docker Compose, una clave de la API de Gemini y, para la comparación de modelos, una de OpenAI. La aplicación ocupa unos 2.4~GB de memoria, por lo que el servidor debe tener al menos 4~GB. La primera ejecución descarga los modelos E5 y CLIP (unos 1.7~GB), que quedan guardados en un volumen.

\textbf{Instalación local.} Se copia el archivo de ejemplo de variables de entorno, se completan las claves y se levantan los servicios; las migraciones se aplican al arrancar. Luego se carga el catálogo ficticio de demostración:

{\scriptsize\setstretch{1.0}
\begin{verbatim}
cp .env.example .env
docker compose up --build
docker compose exec app python -m scripts.cargar_demo
\end{verbatim}
}
```

El panel queda en \texttt{http://localhost:8000/panel} y el chat del cliente en \texttt{http://localhost:8000/chat/moda-demo}. La Tabla~\ref{tab:variables} describe las variables de entorno.

```latex
\begin{table}[!htbp]
\centering
\caption{Variables de entorno del PMV}
\label{tab:variables}
\setstretch{1.0}\small
\begin{tabular}{>{\raggedright\arraybackslash}p{4.4cm} >{\raggedright\arraybackslash}p{8.6cm}}
\hline
\textbf{Variable} & \textbf{Contenido} \\
\hline
\texttt{GEMINI\_API\_KEY} & Clave de la API de Gemini (obligatoria) \\
\texttt{OPENAI\_API\_KEY} & Clave de la API de OpenAI (opcional, para comparar modelos) \\
\texttt{VENDE\_DEMO\_CLAVE} & Contraseña de la cuenta de demostración \\
\texttt{POSTGRES\_CLAVE} & Contraseña de la base de datos en el servidor \\
\texttt{DOMINIO} & Dominio del servidor, para el certificado HTTPS \\
\texttt{TELEGRAM\_BOT\_TOKEN} & Token del bot de Telegram (opcional) \\
\texttt{TELEGRAM\_NEGOCIO} & Negocio que atiende el bot de Telegram \\
\texttt{VENDE\_URL\_PUBLICA} & Dirección pública del panel, para los enlaces de los avisos al dueño (en el servidor se toma del dominio) \\
\hline
\end{tabular}
\notatab{El archivo de variables de entorno no se sube al repositorio y, en el servidor, solo puede leerlo el usuario que ejecuta la aplicación. Telegram admite un solo lector por token: una copia local del PMV no debe iniciar el bot con el token del servidor.}{Elaboración propia.}
\end{table}

\textbf{Configuración versionada.} Los parámetros que afectan a las respuestas están en los archivos de \texttt{config/} (Tabla~\ref{tab:parametros}). Al cambiar cualquiera de ellos cambia la huella de la configuración que se registra con cada respuesta. Para cambiar el modelo de representación de textos o de imágenes hay que reconstruir el índice con \texttt{python -m scripts.reindexar}; para medir sin el componente de visión basta desactivar el interruptor \texttt{habilitada} de \texttt{config/vision.yaml}.

\textbf{Despliegue en un servidor.} El PMV de este estudio se desplegó en un servidor virtual con Ubuntu 24.04, siguiendo estos pasos:
```
<!-- lista: enumerate [leftmargin=1.2cm,itemsep=2pt] -->
1. Acceso por SSH solo con llave, sin contraseña, y un usuario sin privilegios de administrador para ejecutar la aplicación.
2. Cortafuegos con los puertos 22 (SSH), 80 y 443 (web) abiertos, y actualizaciones de seguridad automáticas.
3. Instalación de Docker, copia del repositorio y creación del archivo de variables de entorno con permisos de lectura solo para su dueño.
4. Un dominio que apunta a la IP del servidor; el proxy inverso Caddy obtiene y renueva el certificado HTTPS.
5. Arranque con el archivo de producción y carga del catálogo de demostración.
6. Respaldo diario de la base de datos a las 03:30, con los últimos 14 volcados.
<!-- fin de lista -->

```latex
{\scriptsize\setstretch{1.0}
\begin{verbatim}
alias dc='docker compose -f docker-compose.yml -f docker-compose.prod.yml'
dc up -d --build
dc exec app python -m scripts.cargar_demo
\end{verbatim}
}

\textbf{Operación.} La Tabla~\ref{tab:operacion} reúne los comandos de uso diario en el servidor, donde \texttt{dc} es el alias definido en el paso anterior.

\begin{table}[!htbp]
\centering
\caption{Comandos de operación del PMV}
\label{tab:operacion}
\setstretch{1.0}\small
\begin{tabular}{>{\raggedright\arraybackslash}p{5.0cm} >{\raggedright\arraybackslash}p{8.0cm}}
\hline
\textbf{Tarea} & \textbf{Comando} \\
\hline
Estado de los servicios & \texttt{dc ps} \\
Registros de la aplicación y del bot & \texttt{dc logs -f app}; \texttt{dc logs -f telegram} \\
Comprobar la derivación con el modelo real & \texttt{dc exec app python -m scripts.probar\_derivacion} \\
Actualizar a la última versión & \texttt{git pull \&\& dc up -d --build} \\
Reiniciar o detener & \texttt{dc restart}; \texttt{dc down} \\
Restaurar un respaldo & \texttt{gunzip -c ARCHIVO.sql.gz | dc exec -T db psql -U vende vende} \\
\hline
\end{tabular}
\notatab{\texttt{dc down} detiene los servicios sin borrar los datos, que quedan en los volúmenes de Docker.}{Elaboración propia.}
\end{table}

\textbf{Pruebas y evaluación.} Las pruebas automatizadas se ejecutan con \texttt{uv run pytest} y no llaman a la API ni descargan modelos, porque usan un proveedor y codificadores falsos. La evaluación usa los scripts del directorio \texttt{scripts/}: \texttt{corpus} valida el corpus y aplica la partición 20/80; \texttt{evaluar} ejecuta el arnés con cinco repeticiones por consulta y exporta las planillas de calificación; \texttt{indicadores} calcula kappa y los indicadores D3; y \texttt{carga} ejecuta la prueba de carga y calcula D1.4 y D1.5. Las opciones de cada uno se describen en el archivo \textit{README} del repositorio.

\end{document}
```