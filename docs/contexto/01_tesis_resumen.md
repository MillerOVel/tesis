# Resumen de la tesis (estado al 3 de octubre de 2026)

**Título:** Diseño de una plataforma para la creación de agentes conversacionales de ventas
personalizados con capacidades multimodales para microemprendimientos en redes sociales.
**Grado:** Bachiller en Ingeniería de Sistemas, FIIS, Universidad Nacional de Ingeniería (UNI).
**Autor:** Miller Joaquin Obispo Velasquez. **Curso:** termina en diciembre de 2026.
**Nota del primer avance:** 13 (Turnitin: 4 % de similitud).

## Problema

Los microemprendimientos peruanos venden por redes sociales y mensajería y responden a mano
cada consulta (precio, talla, stock, envío), muchas veces con fotos de referencia. Las
herramientas existentes (ManyChat, Tidio, bots de WhatsApp Business) exigen configuración
técnica, usan árboles de decisión, no entienden imágenes y no se adaptan a cada negocio.

- **Problema general:** ¿Cómo diseñar la arquitectura de una plataforma que permita a los
  microemprendimientos crear agentes conversacionales de ventas personalizados, capaces de
  procesar texto e imágenes, e implementarla en un producto mínimo viable funcional, para
  automatizar de manera eficiente y accesible la atención al cliente en redes sociales?
- **Objetivo general:** Diseñar la arquitectura de una plataforma … e implementarla en un
  producto mínimo viable funcional, con el fin de automatizar la atención al cliente en redes
  sociales de manera eficiente y accesible.

| | Problema específico | Objetivo específico | Componente |
|---|---|---|---|
| 1 | ¿Qué arquitectura, implementada en un PMV funcional, integra un motor con RAG y un componente de visión de forma eficiente y desplegable con recursos limitados? | Diseñar la arquitectura e implementarla en un PMV, integrando el motor conversacional con RAG y el componente de visión | D1 Arquitectura y motor conversacional basado en RAG |
| 2 | ¿Cómo diseñar e implementar un módulo de personalización (catálogo, precios, envío, tono) sin exigir conocimientos técnicos? | Diseñar e implementar el módulo de personalización sin código | D2 Personalización sin código |
| 3 | ¿Cómo diseñar e implementar un componente multimodal que, fusionando texto e imagen, mejore la resolución de consultas con imágenes frente a solo texto? | Diseñar e implementar el componente multimodal y su estrategia de fusión | D3 Procesamiento multimodal de imágenes |
| 4 | ¿Cómo validar, mediante un PMV funcional, que la arquitectura satisface los requisitos y es factible para microemprendimientos? | Validar la arquitectura con pruebas sobre el PMV, escenarios de calidad y juicio de expertos | D4 Evaluación del artefacto: validez y factibilidad |

## Tipo de investigación

- Aplicada, tecnológica; paradigma de investigación en ciencias del diseño (Hevner et al., 2004).
- Nivel propositivo; enfoque mixto; diseño no experimental y transversal. Sin hipótesis.
- **Artefacto tecnológico:** "Arquitectura de una plataforma para la creación de agentes
  conversacionales de ventas personalizados con capacidades multimodales", implementada en un PMV.
- Componentes basados en el marco de CRS de Gao et al. (2021) (interfaz, estrategia
  conversacional, motor de recomendación) y en RAG de Gao et al. (2023) (recuperación,
  generación, aumento).

## Método (Figura 7 de la tesis)

1. Análisis del problema y levantamiento de requisitos (entrevistas M1, corpus M2).
2. Diseño de la arquitectura general (OE1).
3. Diseño del módulo de personalización (OE2): bocetos y prototipo navegable antes de programar.
4. Diseño del componente multimodal (OE3).
5. Construcción del PMV funcional (OE1 a OE3) con Scrum Solo.
6. Evaluación del artefacto (OE4).
7. Análisis de resultados y conclusiones.
Si un criterio no se cumple, se ajustan diseño y PMV y se vuelve a evaluar.

## Muestras (octubre a diciembre de 2026)

- **M1:** 5 a 8 microemprendimientos de Lima Metropolitana (moda, calzado, accesorios).
  Requisitos en octubre; prueba de usabilidad del panel en diciembre. Grupo de validación.
- **M2:** corpus de consultas de preventa de los historiales de M1, anonimizado.
  **Mínimo 482 consultas, de ellas 122 con imagen** (Cochran, 1977; 95 % de confianza;
  error 5 % para D3.1 y 10 % para D3.2; incluye 20 % de desarrollo).
- **M3:** 5 expertos (arquitectura de software, IA, comercio electrónico), diciembre
  (Lynn, 1986: entre 3 y 10). Valoran el diseño, **no** el funcionamiento del PMV.
- Unidades de análisis: microemprendimiento (M1), consulta (M2), experto (M3).

## Antecedentes clave (24 estudios, 6 líneas)

L1 CRS multimodal; L2 visión en comercio electrónico; L3 asistentes RAG; L4 adopción en MYPE;
L5 plataformas sin código; L6 comercio conversacional en pequeños negocios.
Datos útiles para el PMV: Jadav (2025) latencia 1.9 s con RAG multimodal; Vy et al. (2025) 65 %
de éxito en ≤5 turnos (moda, multimodal); Vu et al. (2026) SUS 79.7 y 92 % de tareas
completadas en plataforma sin código; Malvin et al. (2022) respuesta humana de 18.55 min por
mensaje en microempresa que vende por WhatsApp.
