---
name: "00-B-1-esquema-de-pasos-seguidos-PROMPT.md"
description: "Indica cómo crear o actualizar el esquema verificable de pasos seguidos en el ejercicio."
creation: "2026-12-01 12:28:51.370629362 +0100"
modified: "2026-12-01 13:08:24.418557616 +0100"
status: in_review
tags:
  - javascript
  - javascript/planificacion/esquema-de-pasos
---

# Prompt para el esquema de pasos seguidos

Actúa como responsable de documentar el proceso de este ejercicio. Trabaja únicamente dentro de `js/014-try-catch/04-ejercicio/` y respeta las instrucciones del repositorio. Usa los archivos del ejercicio y los resultados comprobados durante esta ejecución; no recurras a sesiones guardadas, auditorías ni fuentes externas para completar huecos. No implementes la calculadora ni crees commits.

El **único archivo que este prompt puede crear o modificar**, incluido su frontmatter, es [`00-B-2-esquema-de-pasos-seguidos.md`](00-B-2-esquema-de-pasos-seguidos.md). Los demás archivos se consultan solo como referencia; no los edites ni ejecutes sobre ellos herramientas de actualización. Registra pasos **realmente realizados**, en una secuencia sustentada por los documentos disponibles. Distingue los entregables existentes de las actividades previstas. Si la fecha o el orden exacto de dos acciones no se puede comprobar, evita atribuirles una cronología más precisa que la evidencia.

## 1. Crear el archivo `-2` si no existe

1. Comprueba si existe el destino. Si falta, créalo en esta misma carpeta con el título `# Esquema de pasos seguidos` y un cuerpo inicial breve. No inventes pasos ni resultados.
2. Invoca [`00-A-1-frontmatter-PROMPT.md`](00-A-1-frontmatter-PROMPT.md) para **crear** su frontmatter YAML. Desde la raíz del repositorio, ejecuta `python3 js/014-try-catch/04-ejercicio/scripts/actualizar_frontmatter.py --apply --file requerimiento-y-especificacion/00-B-2-esquema-de-pasos-seguidos.md`. La opción `--file` debe limitar la escritura exclusivamente al destino; no ejecutes el script sin ella.
3. Continúa con el punto 2 para completar el documento recién creado. Todas las instrucciones de actualización están en ese punto.

## 2. Actualizar el archivo `-2` si existe

1. Lee el contenido actual antes de editarlo. Revisa `01-requerimiento.md`, `02-prompt-para-especificacion.md`, `03-roles-analisis.md`, `04-roles-desarrolla.md`, `05-prompt-mejorado.md` y los artefactos pertinentes que existan dentro del ejercicio. Si el destino se acaba de crear en el punto 1, aplica aquí las mismas reglas. Conserva los hechos y enlaces correctos que ya figuren en él.
2. Mantén una introducción que explique el alcance del registro. En `## Pasos documentados`, enumera en orden los hitos ya acreditados. Para cada paso indica qué se hizo, cuál fue el resultado y enlaza el archivo o la prueba local que lo sustenta. Empieza por el requerimiento. Añade hitos nuevos solo cuando haya evidencia; no dupliques pasos al ejecutar de nuevo este prompt.
3. En una sección `## Pendiente`, identifica por separado las decisiones, la especificación, la implementación y las pruebas que todavía falten. No conviertas una intención del requerimiento o de otro prompt en trabajo realizado. Si hay una contradicción o falta evidencia, señálala como pendiente de aclaración.
4. Comprueba que los nombres de archivo y los enlaces relativos funcionan y que el contenido concuerda con el diagrama `00-C-2-diagrama-de-pasos-seguidos.md` cuando exista. Si el diagrama necesita cambios, indícalos sin atribuirlos a este prompt.
5. Invoca [`00-A-1-frontmatter-PROMPT.md`](00-A-1-frontmatter-PROMPT.md) para **actualizar** el frontmatter después de editar el cuerpo. Desde la raíz del repositorio, ejecuta `python3 js/014-try-catch/04-ejercicio/scripts/actualizar_frontmatter.py --apply --file requerimiento-y-especificacion/00-B-2-esquema-de-pasos-seguidos.md` y luego el mismo comando con `--check` en lugar de `--apply`. Revisa `name`, `description`, `creation`, `modified`, `status` y `tags` del destino. Usa un estado acorde con el documento; no declares `completed` ni `approved` sin fundamento. No ejecutes el script sin `--file`.
