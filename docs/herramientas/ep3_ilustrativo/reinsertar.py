"""Reemplaza en main.tex la sección 3.1.1 y el Capítulo IV ya insertados por los generados."""

from pathlib import Path

AQUI = Path(__file__).parent
TEX = Path(__file__).resolve().parents[2] / "tesis" / "main.tex"
s = TEX.read_text(encoding="utf-8")
ini = s.index("\subsection{Caracterización del proceso actual de atención}")
fin = s.index("\n\n\subsection{Requisitos funcionales y de calidad de la plataforma}", ini)
s = s[:ini] + (AQUI / "s311.tex").read_text(encoding="utf-8").rstrip("\n") + s[fin:]
ini = s.index("\chapter{Análisis y discusión de resultados}")
fin = s.index("La revisión de la literatura que sustenta los antecedentes", ini)
s = s[:ini] + (AQUI / "cap4.tex").read_text(encoding="utf-8").rstrip("\n") + "\n\n" + s[fin:]
TEX.write_text(s, encoding="utf-8")
print("ok")
