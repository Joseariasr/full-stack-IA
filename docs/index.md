---
name: "index.md"
description: "Adapta el plan documental ligero al ejercicio de la calculadora y enlaza sus fuentes vigentes."
creation: "2026-12-01 13:56:30.982470343 +0100"
modified: "2026-12-01 14:00:36.218462929 +0100"
status: in_review
tags:
  - javascript
  - javascript/calculadora/documentacion
---

# Documentación del ejercicio 04

## Alternativa adoptada

Se aplica la alternativa **«Producto pequeño, un equipo»** del [plan de implantación](../kb/plan-implantacion-documentacion-software.md). Este ejercicio parte de un único requerimiento para una calculadora en Node.js; en la carpeta todavía no hay especificación final ni implementación de la calculadora. Por su alcance actual, basta con enlazar los documentos existentes y añadir los artefactos que hagan falta al avanzar. No se presupone una API, un servicio desplegado ni obligaciones regulatorias.

## Mapa de lectura y estado

| Información | Fuente de verdad | Estado actual | Responsable por rol |
|---|---|---|---|
| Necesidad y alcance | [Requerimiento](../requerimiento-y-especificacion/01-requerimiento.md) | En revisión; plantea cuatro operaciones, manejo de errores y pruebas | Análisis o representante del usuario |
| Comportamiento verificable y criterios de aceptación | `requerimiento-y-especificacion/06-especificacion.md`, cuando se cree | Pendiente; deben resolverse las dudas del requerimiento antes de darlo por aprobado | Análisis y desarrollo |
| Decisiones técnicas significativas | ADR en `docs/`, solo si surge una decisión que convenga conservar | Ninguna decisión registrada todavía | Desarrollo |
| Verificación de la calculadora | Casos y resultados de pruebas, cuando existan | Pendiente; los [tests actuales](../tests/test_actualizar_frontmatter.py) comprueban la herramienta de frontmatter, no la calculadora | Pruebas y desarrollo |
| Ejecución y mantenimiento | Instrucciones junto a la futura implementación | Pendiente de la implementación | Desarrollo |
| Vocabulario y normas de referencia | [Glosario](../kb/glosario-siglas-especificacion-software.md) e [inventario ISO](../kb/normas-iso-relacionadas-especificacion-software.md) | Disponibles como consulta, sin implicar conformidad normativa | Responsable de documentación |

Los [prompts, análisis de roles y diagramas](../requerimiento-y-especificacion/) explican cómo se ha trabajado, pero el requerimiento y la futura especificación son las fuentes para decidir el comportamiento esperado.

## Aplicación gradual

1. Acordar qué significa «número indeterminado de números»: cantidad mínima, entradas válidas, orden de resta y división, y resultado ante división por cero. Registrar la respuesta en la especificación, sin dar por aceptadas opciones todavía abiertas.
2. Dar identificadores estables a los requisitos y enlazar cada uno con sus criterios de aceptación. Mantener el requerimiento como origen y la especificación como definición verificable.
3. Usar una operación que incluya un caso de error como piloto documental. Relacionar su requisito, la decisión técnica si la hubiera y una prueba de cada nivel solicitado que corresponda: *smoke*, unitaria e integración.
4. Añadir instrucciones de ejecución cuando exista la calculadora. Revisar este índice y los enlaces en el mismo cambio que altere comportamiento, pruebas o decisiones.

Una ADR solo se crea cuando exista una alternativa técnica con consecuencias relevantes. Los contratos de interfaz, objetivos de servicio y procedimientos de operación se incorporan si el ejercicio llega a necesitarlos. La revisión de un documento corresponde al rol indicado en la tabla; un estado «en revisión» no equivale a aprobación.
