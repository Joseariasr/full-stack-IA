---
name: "03-roles-analisis.md"
description: "Explica y justifica los roles aplicados al análisis del requerimiento de la calculadora."
creation: "2026-12-01 12:28:51.370629362 +0100"
modified: "2026-12-01 12:28:51.370629362 +0100"
status: in_review
tags:
  - javascript
  - javascript/calculadora/analisis
---

# Roles empleados en el análisis

Estos roles son perspectivas que he aplicado al leer `01-requerimiento.md`; no representan un equipo de personas ni una implementación ya realizada.

## 1. Analista de requisitos

- **Análisis realizado:** separé las cuatro operaciones, la cantidad indeterminada de operandos, el manejo de errores, las tres clases de pruebas y Node.js como restricciones explícitas. Detecté decisiones pendientes: cómo recibir los números, qué hacer con cero o un operando, en qué orden restar y dividir, y cómo presentar el resultado.
- **Justificación:** el requerimiento es breve y esas decisiones cambian el comportamiento observable del programa. La especificación debe acordarlas antes del desarrollo.

## 2. Especialista en JavaScript y Node.js

- **Análisis realizado:** identifiqué casos propios del lenguaje que la especificación debe cubrir: valores no numéricos, `NaN`, `Infinity`, división entre cero y errores que deben lanzarse explícitamente para que `catch` pueda tratarlos. También distinguí la finalidad de `finally` de la gestión del resultado.
- **Justificación:** en JavaScript algunos cálculos inválidos producen un valor especial sin lanzar una excepción. Pedir `try-catch-finally` no determina por sí solo la política de errores.

## 3. Arquitecto de software

- **Análisis realizado:** evalué qué decisiones arquitectónicas habrá que someter a aprobación: entrada y salida, separación del cálculo, organización por funcionalidades y ubicación de las responsabilidades compartidas.
- **Justificación:** el encargo exige considerar SOLID y Vertical Slice Architecture, pero una calculadora pequeña también requiere evitar módulos o abstracciones sin una responsabilidad real.

## 4. Diseñador de pruebas

- **Análisis realizado:** distinguí el arranque básico del programa (smoke), las reglas aisladas de cada operación (unitarias) y el recorrido entre entrada, cálculo y salida (integración).
- **Justificación:** «superar tests» no ofrece casos ni criterios de éxito; esos casos deben derivarse de reglas funcionales previamente aclaradas.
