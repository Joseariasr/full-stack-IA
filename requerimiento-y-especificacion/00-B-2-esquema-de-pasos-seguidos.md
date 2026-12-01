---
name: "00-B-2-esquema-de-pasos-seguidos.md"
description: "Registra los pasos documentados del ejercicio y distingue las fases de desarrollo pendientes."
creation: "2026-12-01 12:28:51.370629362 +0100"
modified: "2026-12-01 12:50:42.398589725 +0100"
status: in_review
tags:
  - javascript
  - javascript/planificacion/esquema-de-pasos
---

# Esquema de pasos seguidos

Este registro sigue los entregables comprobables del ejercicio desde el requerimiento. Cuando los archivos no permiten determinar el orden temporal exacto, la secuencia expresa la relación entre los documentos, sin atribuirles fechas no verificadas. La calculadora aún no está implementada.

## Pasos documentados

1. **Plantear el ejercicio.** Se describieron cuatro operaciones sobre un número indeterminado de operandos, el manejo de errores con `try-catch-finally`, las pruebas requeridas y Node.js como tecnología. Resultado: [`01-requerimiento.md`](01-requerimiento.md).
2. **Formular el encargo de especificación.** Se pidió analizar el requerimiento, justificar los roles y preparar un prompt socrático que contemple SOLID y Vertical Slice Architecture. El encargo original indicó que sus prompts no se ejecutaran en esa fase. Resultado: [`02-prompt-para-especificacion.md`](02-prompt-para-especificacion.md).
3. **Documentar las perspectivas de análisis.** Se explicaron los roles de análisis de requisitos, JavaScript y Node.js, arquitectura y diseño de pruebas. Resultado: [`03-roles-analisis.md`](03-roles-analisis.md).
4. **Proponer los roles de desarrollo.** Se describieron responsabilidades para requisitos, arquitectura, operaciones, interfaz de ejecución y pruebas. Son roles propuestos, no constancia de implementación. Resultado: [`04-roles-desarrolla.md`](04-roles-desarrolla.md).
5. **Redactar el prompt mejorado de especificación.** Se ordenaron las preguntas pendientes, la propuesta de arquitectura y la condición de aprobación previa a `06-especificacion.md`. Resultado: [`05-prompt-mejorado.md`](05-prompt-mejorado.md).
6. **Preparar y aplicar el frontmatter Markdown.** Se redactó el encargo de metadatos, se creó la herramienta Python y se añadieron pruebas para ella. Los documentos Markdown de este ejercicio recibieron frontmatter; estas pruebas verifican la herramienta de metadatos, no la calculadora. Resultados: [`00-A-1-frontmatter-PROMPT.md`](00-A-1-frontmatter-PROMPT.md), [`actualizar_frontmatter.py`](../scripts/actualizar_frontmatter.py) y [`test_actualizar_frontmatter.py`](../tests/test_actualizar_frontmatter.py).
7. **Preparar el mantenimiento del registro.** Se redactaron los prompts para crear o actualizar este esquema y el diagrama, y se completó el registro de los pasos acreditados. Resultados: [`00-B-1-esquema-de-pasos-seguidos-PROMPT.md`](00-B-1-esquema-de-pasos-seguidos-PROMPT.md) y [`00-C-1-diagrama-de-pasos-seguidos-PROMPT.md`](00-C-1-diagrama-de-pasos-seguidos-PROMPT.md); vista gráfica en [`00-C-2-diagrama-de-pasos-seguidos.md`](00-C-2-diagrama-de-pasos-seguidos.md).

## Pendiente

- **Decisiones:** responder con el usuario las preguntas planteadas en el
  [prompt mejorado](05-prompt-mejorado.md): forma de invocación y de
  entrada-salida, significado de «número indeterminado de números» (incluidos
  cero y un operando), orden de resta y división con varios operandos,
  formatos numéricos y datos inválidos (incluida la división entre cero),
  errores que se lanzan o muestran y acción observable de `catch` y `finally`,
  y criterios de éxito de las pruebas. No consta en los documentos del
  ejercicio ninguna de estas decisiones como confirmada.
- **Arquitectura:** proponerla según Vertical Slice Architecture y obtener la
  aprobación explícita del usuario antes de fijarla.
- **Especificación:** redactar `06-especificacion.md` solo cuando se cumplan
  las condiciones del prompt mejorado. Ese archivo aún no existe.
- **Implementación:** desarrollar la calculadora Node.js conforme a la
  especificación aprobada.
- **Pruebas de la aplicación:** ejecutar y registrar las pruebas smoke,
  unitarias y de integración solicitadas en el [requerimiento](01-requerimiento.md).
