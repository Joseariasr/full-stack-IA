---
name: "00-C-1-diagrama-de-pasos-seguidos-PROMPT.md"
description: "Indica cómo crear o actualizar el diagrama Mermaid de los pasos seguidos en el ejercicio."
creation: "2026-12-01 12:28:51.370629362 +0100"
modified: "2026-12-01 13:08:24.494557613 +0100"
status: in_review
tags:
  - javascript
  - javascript/planificacion/diagrama-de-pasos
---

# Prompt para el diagrama de pasos seguidos

Actúa como responsable de representar el proceso documentado de este ejercicio. Trabaja únicamente dentro de `js/014-try-catch/04-ejercicio/` y respeta las instrucciones del repositorio. Usa los archivos del ejercicio y los resultados comprobados durante esta ejecución; no recurras a sesiones guardadas, auditorías ni fuentes externas para completar huecos. No implementes la calculadora ni crees commits.

El **único archivo que este prompt puede crear o modificar**, incluido su frontmatter, es [`00-C-2-diagrama-de-pasos-seguidos.md`](00-C-2-diagrama-de-pasos-seguidos.md). Los demás archivos se consultan solo como referencia; no los edites ni ejecutes sobre ellos herramientas de actualización. Usa [`00-B-2-esquema-de-pasos-seguidos.md`](00-B-2-esquema-de-pasos-seguidos.md) como referencia para los hitos y su orden. Representa las tareas previstas como pendientes, sin insinuar que ya se ejecutaron.

## 1. Crear el archivo `-2` si no existe

1. Comprueba si existe el destino. Si falta, créalo en esta misma carpeta con el título `# Diagrama de pasos seguidos` y un cuerpo inicial breve. No inventes nodos ni resultados.
2. Invoca [`00-A-1-frontmatter-PROMPT.md`](00-A-1-frontmatter-PROMPT.md) para **crear** su frontmatter YAML. Desde la raíz del repositorio, ejecuta `python3 js/014-try-catch/04-ejercicio/scripts/actualizar_frontmatter.py --apply --file requerimiento-y-especificacion/00-C-2-diagrama-de-pasos-seguidos.md`. La opción `--file` debe limitar la escritura exclusivamente al destino; no ejecutes el script sin ella.
3. Continúa con el punto 2 para completar el documento recién creado. Todas las instrucciones de actualización están en ese punto.

## 2. Actualizar el archivo `-2` si existe

1. Lee el diagrama actual y el esquema `00-B-2-esquema-de-pasos-seguidos.md`. Si el destino se acaba de crear en el punto 1, aplica aquí las mismas reglas. Conserva los nodos y enlaces que continúen siendo correctos y comprueba los hechos contra los archivos del ejercicio.
2. Mantén una introducción breve y al menos un bloque Mermaid `flowchart`. Empieza por `01-requerimiento.md`. Representa cada hito acreditado del esquema como un nodo identificable y respeta su secuencia. Usa etiquetas legibles y evita nodos duplicados.
3. Diferencia visualmente los pasos realizados de los pendientes, por ejemplo con flechas continuas para los primeros y discontinuas para los segundos. Incluye una leyenda textual. No muestres la especificación, la implementación o las pruebas como terminadas si aún no existen resultados verificables.
4. Mantén enlaces Markdown relativos a los documentos de apoyo fuera del bloque Mermaid. Comprueba que el diagrama tenga sintaxis Mermaid válida, que los enlaces funcionen y que los hitos y pendientes coincidan con el esquema. Si el esquema necesita cambios, indícalos sin atribuirlos a este prompt.
5. Invoca [`00-A-1-frontmatter-PROMPT.md`](00-A-1-frontmatter-PROMPT.md) para **actualizar** el frontmatter después de editar el cuerpo. Desde la raíz del repositorio, ejecuta `python3 js/014-try-catch/04-ejercicio/scripts/actualizar_frontmatter.py --apply --file requerimiento-y-especificacion/00-C-2-diagrama-de-pasos-seguidos.md` y luego el mismo comando con `--check` en lugar de `--apply`. Revisa `name`, `description`, `creation`, `modified`, `status` y `tags` del destino. Usa un estado acorde con el documento; no declares `completed` ni `approved` sin fundamento. No ejecutes el script sin `--file`.
