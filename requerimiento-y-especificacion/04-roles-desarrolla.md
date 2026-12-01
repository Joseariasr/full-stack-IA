---
name: "04-roles-desarrolla.md"
description: "Propone y justifica los roles para desarrollar la calculadora tras acordar los requisitos y la arquitectura."
creation: "2026-12-01 12:28:51.370629362 +0100"
modified: "2026-12-01 12:28:51.370629362 +0100"
status: in_review
tags:
  - javascript
  - javascript/calculadora/desarrollo
---

# Roles propuestos para el desarrollo

Estos roles se aplicarían después de cerrar las preguntas de requisitos y obtener la aprobación de la arquitectura. Una misma persona o agente puede asumir varios.

## 1. Responsable de requisitos y criterios de aceptación

- **Responsabilidad:** convertir las respuestas del usuario en reglas verificables para operandos, operaciones, resultados y errores; mantener trazabilidad con `01-requerimiento.md`.
- **Justificación:** evita que quien implemente decida por su cuenta el comportamiento en los casos no descritos.

## 2. Arquitecto de Node.js

- **Responsabilidad:** proponer la estructura por funcionalidades, sus límites y dependencias, explicar cómo aplica SOLID de forma proporcional y solicitar aprobación antes de fijarla.
- **Justificación:** la arquitectura debe permitir probar cada operación y la interacción completa sin añadir complejidad que el ejercicio no necesita.

## 3. Desarrollador de las operaciones

- **Responsabilidad:** implementar las cuatro operaciones y la validación acordada, organizadas en los módulos funcionales aprobados; emplear `try-catch-finally` según la política de errores especificada.
- **Justificación:** reúne la lógica de negocio y sus casos límite en unidades pequeñas cuya conducta pueda comprobarse.

## 4. Desarrollador de la interfaz de ejecución

- **Responsabilidad:** conectar la forma de entrada y salida elegida con las operaciones, y definir el comportamiento visible de errores y finalización.
- **Justificación:** separa el cálculo de la interacción con Node.js y hace posible probar el flujo completo.

## 5. Ingeniero de pruebas y revisor

- **Responsabilidad:** preparar pruebas smoke, unitarias y de integración a partir de los criterios de aceptación; revisar que errores, límites de los módulos y principios SOLID coincidan con lo aprobado.
- **Justificación:** verifica tanto las reglas aritméticas como la conexión entre componentes, sin convertir la estructura interna en un requisito artificial.
