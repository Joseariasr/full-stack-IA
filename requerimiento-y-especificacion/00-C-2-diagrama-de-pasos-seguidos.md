---
name: "00-C-2-diagrama-de-pasos-seguidos.md"
description: "Representa en Mermaid los pasos documentados del ejercicio y las fases pendientes."
creation: "2026-12-01 12:28:51.370629362 +0100"
modified: "2026-12-01 12:47:05.150596293 +0100"
status: in_review
tags:
  - javascript
  - javascript/planificacion/diagrama-de-pasos
---

# Diagrama de pasos seguidos

El diagrama resume los hitos del [esquema de pasos seguidos](00-B-2-esquema-de-pasos-seguidos.md). La secuencia entre documentos no implica una fecha exacta cuando esta no está acreditada. La calculadora todavía no se ha implementado.

```mermaid
flowchart TD
    R["1. Requerimiento"] --> P["2. Encargo de especificación"]
    P --> A["3. Roles de análisis"]
    A --> D["4. Roles de desarrollo propuestos"]
    D --> M["5. Prompt mejorado de especificación"]
    M --> F["6. Prompt, script y pruebas de frontmatter"]
    F --> G["7. Prompts y registro de pasos"]

    G -.-> Q["Decisiones y aprobación de arquitectura"]
    Q -.-> E["06-especificacion.md"]
    E -.-> I["Implementación Node.js"]
    I -.-> T["Pruebas smoke, unitarias y de integración"]
```

Las **flechas continuas** conectan entregables documentados; las **discontinuas** señalan tareas pendientes. Los nodos 1 a 5 se apoyan, respectivamente, en el [requerimiento](01-requerimiento.md), el [encargo original](02-prompt-para-especificacion.md), los [roles de análisis](03-roles-analisis.md), los [roles de desarrollo](04-roles-desarrolla.md) y el [prompt mejorado](05-prompt-mejorado.md). El nodo 6 se apoya en el [prompt de frontmatter](00-A-1-frontmatter-PROMPT.md), el [script](../scripts/actualizar_frontmatter.py) y sus [pruebas](../tests/test_actualizar_frontmatter.py). El nodo 7 se apoya en los prompts del [esquema](00-B-1-esquema-de-pasos-seguidos-PROMPT.md) y del [diagrama](00-C-1-diagrama-de-pasos-seguidos-PROMPT.md).
