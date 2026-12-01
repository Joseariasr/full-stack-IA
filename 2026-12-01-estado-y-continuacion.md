---
name: "2026-12-01-estado-y-continuacion.md"
description: "Resume el estado del ejercicio y ofrece un prompt acotado para reanudarlo en otra sesión."
creation: "2026-12-01 14:01:00.750462187 +0100"
modified: "2026-12-01 14:01:24.798461460 +0100"
status: in_review
tags:
  - javascript
  - javascript/calculadora/continuacion
---

# Estado del ejercicio al cierre del 1 de diciembre de 2026

## Dónde está el trabajo

El ejercicio parte del [requerimiento de una calculadora Node.js](requerimiento-y-especificacion/01-requerimiento.md): suma, resta, multiplicación y división de un número indeterminado de operandos, manejo de errores con `try-catch-finally` y pruebas *smoke*, unitarias y de integración.

Se documentaron el encargo original, los roles de análisis y desarrollo, un [prompt mejorado para elaborar la especificación](requerimiento-y-especificacion/05-prompt-mejorado.md), un [esquema de pasos](requerimiento-y-especificacion/00-B-2-esquema-de-pasos-seguidos.md) y un [diagrama](requerimiento-y-especificacion/00-C-2-diagrama-de-pasos-seguidos.md). Los roles propuestos no acreditan que se haya desarrollado la calculadora.

La documentación se adaptó a la alternativa **«Producto pequeño, un equipo»**. El [índice documental](docs/index.md) identifica las fuentes de verdad y lo pendiente. El directorio `kb/`, antes situado en la raíz del repositorio, está ahora dentro de este ejercicio y contiene el glosario, el inventario de normas ISO relacionadas y el plan de implantación. Se añadió frontmatter a esos documentos y al índice. El [script de frontmatter](scripts/actualizar_frontmatter.py) incluye sus descripciones y etiquetas.

**Comprobaciones realizadas hoy:** el script informó de 15 Markdown correctos y ninguno pendiente tras añadir este relevo; las 10 pruebas de la herramienta de frontmatter pasaron; se comprobaron los enlaces locales de la documentación, sin enlaces rotos. Estas comprobaciones no prueban la calculadora.

**Estado Git al cierre:** siguen modificados los prompts `00-B-1` y `00-C-1`, el script de frontmatter y sus tests. Son nuevos en el árbol de trabajo `docs/`, `kb/` y este archivo. No se ha creado un commit para estos cambios.

## Lo que sigue abierto

- No existe `requerimiento-y-especificacion/06-especificacion.md`. Tampoco existe una implementación de la calculadora ni pruebas de esa aplicación. Los tests actuales prueban solo la herramienta de frontmatter.
- No constan decisiones confirmadas sobre invocación y entrada/salida; mínimo de operandos; orden de resta y división; formatos y entradas inválidas; división entre cero; comportamiento observable de `catch` y `finally`; ni criterios de éxito de las tres clases de pruebas.
- La arquitectura basada en Vertical Slice Architecture aún debe proponerse y recibir aprobación explícita del usuario antes de redactar `06-especificacion.md`. No se debe presentar una propuesta como aprobada.
- El esquema y el diagrama de pasos todavía no recogen la reciente incorporación de `docs/` y el traslado de `kb/`. Pueden actualizarse cuando se continúe el registro del trabajo.
- Hay cambios locales sin commit en este ejercicio. Antes de editar mañana, comprueba su estado dentro de esta carpeta y conserva los cambios existentes.

## Prompt para una sesión nueva

Copia el siguiente bloque en la nueva sesión:

```text
Retoma el ejercicio en `js/014-try-catch/04-ejercicio/`.

Carga únicamente estos tres archivos, en este orden:
1. `js/014-try-catch/04-ejercicio/2026-12-01-estado-y-continuacion.md`
2. `js/014-try-catch/04-ejercicio/requerimiento-y-especificacion/01-requerimiento.md`
3. `js/014-try-catch/04-ejercicio/requerimiento-y-especificacion/05-prompt-mejorado.md`

Respeta las instrucciones del repositorio que te entregue el entorno. Para el contenido de este encargo, consulta solo archivos de `js/014-try-catch/04-ejercicio/`. No leas el resto del repositorio ni fuentes externas; no recuperes sesiones guardadas, memorias, análisis o auditorías. Abre otro archivo de esta carpeta únicamente si una decisión o edición concreta lo requiere. Antes de modificar algo, comprueba el estado Git de esta carpeta y conserva los cambios locales.

Continúa desde la fase de preguntas del prompt mejorado. Los documentos de roles ya existen: no los recrees por defecto. Presenta en tandas breves las decisiones funcionales que faltan, explica por qué importan y espera mis respuestas. No completes las respuestas por inferencia. Después, propón una arquitectura proporcionada basada en Vertical Slice Architecture y solicita mi aprobación explícita. Solo tras resolver lo esencial y recibir esa aprobación, redacta `requerimiento-y-especificacion/06-especificacion.md`. No implementes ni pruebes la calculadora en esta fase. Si otro archivo de documentación queda desactualizado por las decisiones confirmadas, actualízalo dentro del mismo ejercicio.
```
