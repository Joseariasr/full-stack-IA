---
name: "plan-implantacion-documentacion-software.md"
description: "Presenta alternativas para implantar documentación de software y su aplicación al ejercicio."
creation: "2026-12-01 13:22:07.170532740 +0100"
modified: "2026-12-01 13:56:31.070470340 +0100"
status: in_review
tags:
  - javascript
  - javascript/documentacion/planificacion
---

# Plan para implantar documentación de especificación en cualquier proyecto

## Objetivo y principio de selección

Implantar una cadena de información que permita responder: **qué problema resolvemos, qué debe hacer el sistema, por qué se eligió este diseño, qué contratos ofrece y cómo se comprobará y operará**. La documentación debe vivir cerca del trabajo, tener responsables y cambiar cuando cambie el producto. El [glosario de siglas](glosario-siglas-especificacion-software.md) aclara los nombres de los artefactos citados aquí.

Este plan es adaptable: una aplicación pequeña puede reunir varios contenidos en pocos Markdown; un sistema regulado o con varios proveedores puede necesitar documentos separados y aprobaciones formales. Elige la profundidad según riesgo, número de equipos, vida útil, coste de fallo y obligaciones externas. **No crees una plantilla por cada sigla del glosario.**

Como referencia para decidir qué información documentar, [ISO/IEC/IEEE 15289:2019](https://www.iso.org/standard/74909.html) describe la finalidad y el contenido de los elementos de información del ciclo de vida. Permite combinarlos o subdividirlos según el proyecto y no prescribe Markdown, carpetas ni herramientas. Para el contenido y la trazabilidad de los requisitos, consulta [ISO/IEC/IEEE 29148:2018](https://www.iso.org/standard/72089.html). Ambas son las ediciones publicadas vigentes a la fecha de esta revisión (2026-12-01), con revisiones en desarrollo. El [inventario de normas relacionadas](normas-iso-relacionadas-especificacion-software.md) ayuda a seleccionar referencias adicionales por área. Este plan propone una forma de aplicarlas, no declara conformidad con ellas.

## 1. Diagnóstico y acuerdo de alcance

1. **Inventaría lo existente.** Localiza requisitos, tickets, decisiones, diagramas, contratos, pruebas, procedimientos operativos y sus propietarios. Señala duplicados, enlaces rotos, decisiones sin razón registrada y requisitos que solo existen en conversaciones.
2. **Identifica lectores y decisiones.** Producto necesita validar el valor; desarrollo, construir; pruebas, comprobar; operaciones, mantener; seguridad y responsables externos, revisar riesgos. Anota qué pregunta debe responder cada documento y quién puede aprobarlo.
3. **Clasifica el riesgo.** Considera datos sensibles, integraciones externas, disponibilidad, irreversibilidad de decisiones y cambios frecuentes. Escoge un nivel inicial de documentación:

| Situación | Conjunto inicial razonable | Añadir cuando aparezca la necesidad |
|---|---|---|
| Producto pequeño, un equipo | Objetivo y alcance, requisitos con criterios de aceptación, ADR para decisiones importantes, pruebas y README operativo | Diagrama de contexto, contrato de API o SLO si hay interfaz o servicio |
| Varios equipos o integraciones | PRD o BRS, SRS con identificadores, ADR, arquitectura, contratos de interfaz y trazabilidad | ICD, revisión formal y plan de migración entre versiones |
| Riesgo alto, regulación o proveedores | Separación explícita de necesidades, requisitos de sistema y software; RTM; decisiones y pruebas auditables; seguridad y recuperación | Plantillas normativas, firmas, líneas base y conservación de evidencias según el marco aplicable |

La separación entre requisitos de negocio, partes interesadas, sistema y software, así como la trazabilidad, está descrita en [ISO/IEC/IEEE 29148:2018](https://www.iso.org/standard/72089.html). La tabla anterior es una **propuesta de adaptación**, no una exigencia de esa norma.

### Aplicación en el ejercicio de la calculadora

Para `js/014-try-catch/04-ejercicio` se adopta la primera alternativa, **«Producto pequeño, un equipo»**. El [índice documental del ejercicio](../docs/index.md) inventaría lo que ya existe, identifica lo que falta y establece una secuencia de trabajo sin crear carpetas o plantillas vacías para cada sigla. El requerimiento de la calculadora sigue siendo la fuente de la necesidad; la especificación, las pruebas y las instrucciones de ejecución se añadirán cuando tengan contenido verificable.

**Entregable:** lista de documentos existentes, problemas y conjunto mínimo elegido. **Criterio de salida:** cada artefacto seleccionado tiene lectores, finalidad y responsable definidos.

## 2. Fuente de verdad, nombres y enlaces

Decide dónde reside la versión vigente de cada dato. Si ya hay una wiki o sistema de requisitos, enlázalo desde el repositorio y evita copiar sus textos sin un mecanismo de sincronización. Si el proyecto trabaja con Git, una estructura posible es:

```text
docs/
  index.md                   # Mapa de lectura y estado de cada documento
  glosario.md                # Expansiones y significados locales
  producto/                  # Problema, alcance, objetivos y exclusiones
  requisitos/                # Requisitos y criterios de aceptación
  decisiones/                # ADR e índice de decisiones vigentes
  arquitectura/              # Vistas y modelos del sistema actual
  contratos/                 # OpenAPI, AsyncAPI, IDL o acuerdos de interfaz
  pruebas/                   # Estrategia, casos y evidencias
  operacion/                 # SLO, recuperación y procedimientos
  plantillas/                # Plantillas realmente usadas
```

Adapta los nombres a las carpetas existentes. En `index.md` explica la ruta de lectura, el propietario y la última revisión de cada sección. Usa identificadores estables, por ejemplo `REQ-001`, `ADR-0001` y `TEST-001`; el título puede cambiar, pero el identificador que enlaza otros artefactos debe mantenerse. Evita numerar por posición de archivo si una inserción obliga a renumerar todo.

Define una política sencilla de estado: **borrador → en revisión → aprobado/vigente → sustituido o retirado**. Una propuesta RFC y una ADR aceptada no son lo mismo: la primera busca comentarios; la segunda conserva una decisión y sus consecuencias. Para una decisión reemplazada, conserva el registro anterior y enlaza el nuevo, como recomiendan las guías de [ADR](https://github.com/architecture-decision-record/architecture-decision-record) y [Microsoft Learn](https://learn.microsoft.com/en-us/azure/well-architected/architect-role/architecture-decision-record).

**Entregable:** índice, glosario local, política de estados y convenciones de nombres. **Criterio de salida:** una persona nueva puede encontrar el requisito, el contrato y la decisión vigentes sin preguntar por enlaces privados.

## 3. Plantillas mínimas y relaciones

Prepara plantillas breves. Cada campo debe aportar una decisión o una comprobación; si nadie usa un campo, elimínalo. Como mínimo:

| Artefacto | Campos indispensables | Cuándo se crea o actualiza |
|---|---|---|
| Objetivo de producto o PRD | Problema, usuarios, resultado medible, alcance, exclusiones, riesgos y responsable | Al iniciar una iniciativa y cuando cambia su objetivo |
| Requisito o SRS | ID, fuente, comportamiento o cualidad, condiciones, prioridad, criterios de aceptación, estado y versión | Antes de implementar una regla; al cambiar su contrato |
| ADR | ID, contexto, opciones, decisión, razones, consecuencias, estado y enlaces a requisitos | Antes o junto a una decisión arquitectónica significativa; se sustituye si cambia |
| Vista de arquitectura | Contexto, límites, componentes, relaciones, supuestos y fecha de revisión | Al introducir o alterar una frontera relevante |
| Contrato de interfaz | Operaciones o eventos, tipos, errores, seguridad, versión y compatibilidad | Antes de integrar productores y consumidores; con cada cambio compatible o incompatible |
| Pruebas | Requisito cubierto, escenario, datos, resultado esperado, nivel y evidencia | Al precisar los criterios de aceptación y al ejecutar la verificación |
| Operación | Indicador, objetivo, alertas, responsables, recuperación y ensayo | Antes de poner en servicio una capacidad con riesgo operativo |

Un requisito de calidad debe ser medible. Por ejemplo, sustituye «el servicio será rápido» por «el 95 % de las respuestas de la operación X tardará menos de Y ms bajo Z solicitudes por segundo en el entorno E». Registra cómo se medirá y quién acepta el umbral. Esta formulación permite relacionar un NFR, su ADR, una prueba de carga y un SLO sin convertirlos en el mismo documento.

La relación mínima puede visualizarse así:

```mermaid
flowchart LR
    N["Necesidad y alcance"] --> R["Requisito con ID y aceptación"]
    R --> D["Decisión y diseño"]
    R --> C["Contrato de interfaz"]
    R --> T["Caso y resultado de prueba"]
    D --> T
    C --> T
    T --> O["Operación y revisión"]
```

No hacen falta siete documentos para cada cambio: los nodos representan **tipos de información**. [ISO/IEC/IEEE 15289:2019](https://www.iso.org/standard/74909.html) permite combinar o dividir elementos de información según el contexto. Una RTM puede ser una tabla ligera o un conjunto de enlaces bidireccionales. Ejemplo: `REQ-014` enlaza `ADR-0007`, `openapi.yaml#/paths/...` y `TEST-032`; si cambia `REQ-014`, esos enlaces delimitan la revisión de impacto. [ISO/IEC/IEEE 29148:2018](https://www.iso.org/standard/72089.html) trata la trazabilidad de requisitos; la [especificación OpenAPI](https://spec.openapis.org/oas/) permite expresar contratos HTTP procesables por herramientas.

**Entregable:** plantillas elegidas y regla de enlace entre artefactos. **Criterio de salida:** para una función piloto se puede seguir la cadena desde la necesidad hasta su prueba sin saltos implícitos.

## 4. Piloto de una función real

Elige una función acotada que incluya una regla, un error y una decisión técnica. Ejecuta este flujo antes de extender las plantillas a todo el proyecto:

1. Producto o análisis redacta la necesidad, el alcance y las preguntas abiertas. No marca «aprobado» lo que aún depende de una respuesta.
2. Desarrollo y pruebas refinan requisitos y ejemplos de aceptación; asignan IDs y documentan límites, errores y requisitos de calidad.
3. Quienes deciden la arquitectura registran una ADR si hay una elección significativa. Si la incertidumbre exige una PoC, registran su hipótesis y resultado antes de aceptar la decisión.
4. El equipo define o modifica el contrato de interfaz si otros componentes dependen de él. Para HTTP puede usar OAS; para eventos, AsyncAPI u otro contrato apropiado.
5. Se escriben y ejecutan las pruebas correspondientes. El resultado enlaza el requisito, pero el hecho de pasar las pruebas técnicas no equivale automáticamente a aceptación de producto.
6. La revisión de la entrega comprueba enlaces, coherencia, riesgos y estado de la documentación. Después se incorpora la función al índice y a las instrucciones operativas pertinentes.

La documentación de pruebas puede adaptarse al tipo de proyecto; la [serie ISO/IEC/IEEE 29119](https://committee.iso.org/sites/jtc1sc7/home/projects/flagship-standards/isoiecieee-29119-series.html) ofrece procesos y productos de información, sin obligar a que un equipo pequeño adopte toda la serie.

**Entregable:** un ejemplo completo y revisado. **Criterio de salida:** quienes no escribieron la documentación pueden reconstruir el comportamiento esperado, la razón del diseño y la evidencia de aceptación.

## 5. Revisión, aprobación y cambios

Asigna responsabilidades por **rol**, aunque una persona cubra varios:

| Rol | Responsabilidad documental |
|---|---|
| Producto o representante de usuarios | Aprueba problema, alcance y criterios de aceptación de negocio |
| Análisis o desarrollo | Redacta requisitos verificables y mantiene la trazabilidad |
| Responsable técnico | Revisa arquitectura, contratos y ADR; identifica cambios incompatibles |
| Pruebas | Revisa casos, cobertura, resultados y condiciones de aceptación |
| Seguridad y operación, cuando apliquen | Revisan amenazas, SLO, recuperación y procedimientos |
| Responsable del repositorio | Mantiene índice, enlaces, plantillas y automatizaciones |

Integra la documentación en la revisión de cambios: una propuesta que altera comportamiento, API, arquitectura o operación debe indicar **qué requisito y qué documentos cambian**. Si no cambia ningún documento, la revisión debe poder explicar por qué. Para decisiones, conserva el historial: una ADR aprobada puede ser sustituida, pero su contexto anterior sigue siendo útil.

Define dos comprobaciones distintas:

- **Automáticas:** enlaces internos, sintaxis Markdown, diagramas renderizables, formato de IDs, YAML/JSON válido, contrato de API validable y ausencia de referencias a artefactos inexistentes. Ejecútalas en CI cuando sea práctico.
- **Humanas:** necesidad real, ausencia de contradicciones, criterios medibles, alternativas razonables, riesgos, compatibilidad y aceptación por quien tiene autoridad. Una validación de sintaxis nunca aprueba el contenido.

**Entregable:** lista de revisión y regla de aprobación. **Criterio de salida:** cada documento vigente muestra quién lo mantiene, cómo se revisa y qué decisión o entrega lo modificó.

## 6. Despliegue gradual y mantenimiento

Extiende el sistema después de corregir las plantillas con lo aprendido en el piloto. Migra primero las decisiones y contratos **vigentes**; etiqueta lo histórico sin reescribirlo como si hubiera sido aprobado hoy. Introduce revisiones periódicas o disparadas por cambios: nueva función, cambio de interfaz, incidente, modificación de un objetivo de servicio o sustitución de una ADR.

Mide la utilidad con señales comprobables: requisitos aprobados con criterios de aceptación, enlaces rotos, decisiones significativas sin ADR, contratos que no coinciden con la implementación, pruebas sin requisito relacionado y documentos vigentes sin propietario. Establece umbrales según el proyecto; una métrica de «número de páginas» premia volumen, no comprensión.

Si el sistema opera con objetivos de servicio, enlaza indicadores y objetivos medibles con decisiones de diseño y procedimientos. La [guía SRE](https://sre.google/sre-book/service-level-objectives/) distingue SLI, SLO y SLA; los [objetivos RTO y RPO](https://docs.cloud.google.com/architecture/disaster-recovery) permiten comprobar la recuperación. Si existe riesgo de seguridad o cadena de suministro, adapta las prácticas del [SSDF de NIST](https://csrc.nist.gov/Projects/ssdf) al alcance del producto.

**Criterio de implantación completa:** cualquier cambio importante puede rastrearse desde su motivo hasta su decisión, contrato y verificación; la documentación vigente tiene dueño y se actualiza en el mismo flujo de trabajo que el software.
