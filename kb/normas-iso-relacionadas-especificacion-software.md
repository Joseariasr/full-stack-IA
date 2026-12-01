---
name: "normas-iso-relacionadas-especificacion-software.md"
description: "Inventaría normas ISO vigentes relacionadas con requisitos, calidad, pruebas y documentación."
creation: "2026-12-01 13:37:22.650505062 +0100"
modified: "2026-12-01 13:39:46.830500703 +0100"
status: in_review
tags:
  - javascript
  - javascript/documentacion/normas-iso
---

# Normas ISO vigentes relacionadas con la especificación y la documentación de software

**Revisión:** 2026-12-01. Este inventario recoge las ediciones **publicadas y no retiradas** que tienen una relación directa con las materias del [glosario de siglas](glosario-siglas-especificacion-software.md): requisitos, arquitectura, documentación, calidad, pruebas, seguridad y operación. «Vigente» describe el estado de publicación en el catálogo de ISO; **no significa que todas sean obligatorias para un proyecto**. Los títulos en español y las aplicaciones prácticas son resúmenes orientativos. Cada referencia enlaza a su ficha oficial, que permite comprobar la edición y el estado. No se incluyen borradores como si fueran normas publicadas.

El conjunto no puede interpretarse como un catálogo cerrado de toda la ingeniería de software: existen normas específicas para sectores, tecnologías y jurisdicciones que solo cobran relación con un proyecto concreto. Para decidir cuáles aplicar, identifica primero el producto, sus riesgos, sus usuarios y las obligaciones contractuales o regulatorias.

## 1. Ciclo de vida, requisitos y control de la documentación

| Edición publicada | Alcance y caso de uso |
|---|---|
| [ISO/IEC/IEEE 12207:2026](https://www.iso.org/standard/90219.html) | Procesos del ciclo de vida del **software**. Sirve para situar adquisición, desarrollo, operación, mantenimiento y retirada, y para asignar responsabilidades a los productos de información. Sustituye a 12207:2017. |
| [ISO/IEC/IEEE 15288:2023](https://www.iso.org/standard/81702.html) | Procesos del ciclo de vida de **sistemas**. Útil cuando el software forma parte de un sistema con hardware, personas, proveedores y operación. Sustituye a 15288:2015. |
| [ISO/IEC/IEEE 15289:2019](https://www.iso.org/standard/74909.html) | Contenido de los elementos de información del ciclo de vida. Ayuda a identificar finalidad y contenido de planes, descripciones, especificaciones, informes y registros. No prescribe un archivo por elemento ni una herramienta. |
| [ISO/IEC/IEEE 29148:2018](https://www.iso.org/standard/72089.html) | Ingeniería de requisitos. Define procesos y contenidos de información de requisitos; referencia principal para BRS, StRS, SyRS, SRS y trazabilidad. |
| [ISO/IEC/IEEE 24748-1:2024](https://www.iso.org/standard/84709.html) | Guía para adaptar modelos, etapas y procesos del ciclo de vida al contexto del proyecto. Útil para evitar aplicar un mismo flujo documental a todos los tamaños y riesgos. |
| [ISO/IEC/IEEE 24765:2017](https://www.iso.org/standard/71952.html) | Vocabulario de ingeniería de sistemas y software. Referencia para resolver definiciones incompatibles entre equipos o contratos. |
| [ISO/IEC/IEEE 24774:2021](https://www.iso.org/standard/78981.html) | Especificación de la descripción de procesos. Útil cuando hay que documentar de forma consistente actividades, resultados y responsabilidades de un proceso. |
| [ISO/IEC/IEEE 16326:2019](https://www.iso.org/standard/75276.html) | Gestión de proyectos de sistemas y software; especifica el contenido de un plan de gestión del proyecto. Útil cuando el plan es un entregable contractual. |
| [ISO/IEC/IEEE 16085:2021](https://www.iso.org/standard/74371.html) | Gestión de riesgos en el ciclo de vida; define elementos de información y su contenido. Útil para enlazar riesgos, decisiones, controles y evidencia. |
| [ISO/IEC/IEEE 15939:2017](https://www.iso.org/standard/71197.html) | Proceso de medición de sistemas y software. Útil para definir medidas que respondan a una necesidad de información y comprobar su validez. |
| [ISO/IEC/IEEE 15026-1:2025](https://www.iso.org/standard/89808.html) | Vocabulario y conceptos de aseguramiento de sistemas y software. Útil para expresar afirmaciones de confianza y la evidencia que las respalda. |
| [ISO/IEC/IEEE 15026-2:2022](https://www.iso.org/standard/80625.html) | Estructura de los *assurance cases* o argumentos de aseguramiento. Útil cuando hay que justificar una afirmación crítica mediante argumentos y evidencias trazables. |
| [ISO/IEC/IEEE 15026-3:2023](https://www.iso.org/standard/84444.html) | Niveles de integridad del sistema. Útil cuando un proyecto debe graduar la confianza requerida para sistemas con consecuencias de fallo elevadas. |
| [ISO/IEC/IEEE 15026-4:2021](https://www.iso.org/standard/74396.html) | Aseguramiento durante el ciclo de vida. Útil para planear cómo se obtiene y demuestra evidencia sobre el sistema; su revisión está en desarrollo. |
| [ISO/IEC 20246:2017](https://www.iso.org/standard/67407.html) | Revisión de productos de trabajo, incluidos requisitos, diseños y documentos de prueba. Da un proceso y plantillas de revisión independientes de la fase del ciclo de vida. |
| [ISO/IEC 29110-1-1:2024](https://www.iso.org/standard/85337.html) | Panorama de perfiles de ciclo de vida para entidades muy pequeñas. Ayuda a seleccionar un nivel documental proporcionado en equipos pequeños. |
| [ISO 15489-1:2016](https://www.iso.org/standard/62542.html) | Gestión de documentos de archivo y evidencias: creación, captura, metadatos y conservación. Pertinente cuando las aprobaciones y registros deben mantenerse como evidencia. |
| [ISO 10007:2017](https://www.iso.org/standard/10007) | Guía de gestión de la configuración. Útil para controlar versiones, cambios y líneas base de productos y sus documentos asociados. |

**Relación entre ediciones:** la ficha de **15289:2019** remite expresamente a **12207:2017** y **15288:2015**, que eran las ediciones disponibles cuando se publicó. Las ediciones publicadas vigentes de esos procesos son **12207:2026** y **15288:2023**. No debe suponerse que el texto de 15289:2019 ya incorpora los cambios posteriores; al exigir conformidad contractual, comprueba las referencias normativas exactas de cada edición.

## 2. Arquitectura y modelado

| Edición publicada | Alcance y caso de uso |
|---|---|
| [ISO/IEC/IEEE 42010:2022](https://www.iso.org/standard/74393.html) | Estructura y expresión de una **descripción de arquitectura**: interesados, preocupaciones, puntos de vista y modelos. Ayuda a construir una descripción de arquitectura revisable; no establece una plantilla obligatoria de ADR. |
| [ISO/IEC/IEEE 42020:2019](https://www.iso.org/standard/68982.html) | Procesos de gobierno, gestión y elaboración de arquitecturas. Útil para definir quién mantiene y evalúa las vistas arquitectónicas. |
| [ISO/IEC/IEEE 42030:2019](https://www.iso.org/standard/73436.html) | Marco de evaluación de arquitecturas. Útil para justificar una elección mediante criterios, interesados y evidencias. |
| [ISO/IEC 19505-1:2012](https://www.iso.org/standard/32624.html) y [19505-2:2012](https://www.iso.org/standard/52854.html) | UML 2: infraestructura y superestructura. Referencias para intercambiar modelos de estructura y comportamiento con una notación conocida. |
| [ISO/IEC 19510:2013](https://www.iso.org/standard/62652.html) | BPMN 2.0.1. Referencia para especificar procesos de negocio y sus interacciones. |

**ADR, C4 y arc42:** son prácticas o formatos útiles del glosario, pero su uso no queda impuesto por 42010. **ADL** significa *Architecture Description Language* en 42010; algunos equipos usan las mismas letras para *Architecture Decision Log*. Hay que indicar el sentido local.

## 3. Calidad, requisitos de calidad y experiencia de uso

| Edición publicada | Alcance y caso de uso |
|---|---|
| [ISO/IEC 25002:2024](https://www.iso.org/standard/78175.html) | Marco y uso de modelos de calidad SQuaRE. Sirve para elegir un modelo y conectarlo con medidas, requisitos y evaluación. |
| [ISO/IEC 25001:2014](https://www.iso.org/standard/64787.html) | Planificación y gestión de la especificación y evaluación de la calidad. Útil al establecer responsabilidades, métodos y herramientas de evaluación. |
| [ISO/IEC 25010:2023](https://www.iso.org/standard/78176.html) | Modelo de **calidad del producto** con nueve características. Útil para clasificar y revisar requisitos de calidad; sustituye a 25010:2011. |
| [ISO/IEC 25019:2023](https://www.iso.org/standard/78177.html) | Modelo de **calidad en uso**. Útil para requisitos y criterios de aceptación basados en resultados en un contexto de uso definido. |
| [ISO/IEC 25012:2008](https://www.iso.org/standard/35736.html) | Modelo de calidad de datos. Útil al definir requisitos de exactitud, completitud o consistencia de datos estructurados. |
| [ISO/IEC 25020:2019](https://www.iso.org/standard/72117.html) | Marco de medición de calidad. Útil para relacionar características, medidas y resultados cuantitativos. |
| [ISO/IEC 25022:2016](https://www.iso.org/standard/35746.html) | Medidas de calidad en uso. Útil para evaluar resultados de uso medibles; su texto se redactó con el modelo anterior a 25019:2023, por lo que conviene comprobar las correspondencias. |
| [ISO/IEC 25023:2016](https://www.iso.org/standard/35747.html) | Medidas de calidad de producto. Útil para convertir atributos de calidad en medidas verificables; sigue publicada mientras se prepara una revisión. |
| [ISO/IEC 25024:2015](https://www.iso.org/standard/35749.html) | Medidas de calidad de datos vinculadas a 25012. Útil para comprobar requisitos de calidad de datos. |
| [ISO/IEC 25030:2019](https://www.iso.org/standard/72116.html) | Marco de requisitos de calidad para sistemas, software y datos. Útil para obtener, definir y gobernar requisitos no funcionales medibles. |
| [ISO/IEC 25040:2024](https://www.iso.org/standard/83467.html) | Marco de evaluación de calidad de productos TIC, datos y servicios. Útil para planear la evaluación frente a criterios de calidad. |
| [ISO/IEC 25041:2012](https://www.iso.org/standard/35766.html) | Guía de evaluación para desarrolladores, compradores y evaluadores independientes. Útil para aplicar un proceso de evaluación de calidad. |
| [ISO 25065:2019](https://www.iso.org/standard/72189.html) | Formato común para especificar requisitos de usuario. Útil para distinguir necesidades de usuario, requisitos y contexto de uso. Su designación es **ISO**, sin «/IEC». |
| [ISO 9241-210:2019](https://www.iso.org/standard/77520.html) | Diseño centrado en las personas para sistemas interactivos. Útil al validar necesidades, contexto y soluciones con usuarios durante el ciclo de vida. |
| [ISO 9241-171:2025](https://www.iso.org/standard/86308.html) | Accesibilidad del software. Útil para derivar requisitos y evaluaciones de accesibilidad en aplicaciones web y otras interfaces. |

La edición **25010:2011** está retirada: para nuevos documentos, usa **25010:2023** para calidad del producto y **25019:2023** para calidad en uso.

## 4. Pruebas y documentación de pruebas

| Edición publicada | Alcance y caso de uso |
|---|---|
| [ISO/IEC/IEEE 29119-1:2022](https://www.iso.org/standard/81291.html) | Conceptos generales de pruebas. Útil para acordar términos y niveles de prueba. |
| [ISO/IEC/IEEE 29119-2:2021](https://www.iso.org/standard/79428.html) | Procesos de pruebas. Útil para asignar preparación, ejecución, seguimiento y cierre. |
| [ISO/IEC/IEEE 29119-3:2021](https://www.iso.org/standard/79429.html) | Plantillas y productos de **documentación de pruebas**. Es la parte más directamente relacionada con planes, casos, resultados y evidencias. |
| [ISO/IEC/IEEE 29119-4:2021](https://www.iso.org/standard/79430.html) | Técnicas de diseño de pruebas. Útil al seleccionar casos y justificar cobertura. |
| [ISO/IEC/IEEE 29119-5:2024](https://www.iso.org/standard/87233.html) | Pruebas guiadas por palabras clave. Pertinente si el proyecto adopta ese enfoque y necesita intercambio de artefactos entre herramientas. |

Además, el [informe técnico ISO/IEC TR 29119-6:2021](https://www.iso.org/standard/81293.html) ofrece orientación para aplicar la serie en proyectos ágiles. Es una **parte publicada de tipo informe técnico**, no un requisito general de adopción. Hay otras partes sectoriales y partes todavía en preparación; consulta sus fichas antes de incluirlas en una lista de normas vigentes.

## 5. Documentación dirigida a usuarios

| Edición publicada | Alcance y caso de uso |
|---|---|
| [ISO/IEC/IEEE 26511:2018](https://www.iso.org/standard/70879.html) | Gestión de la información para usuarios: estrategia, planificación, producción, revisión y mantenimiento. Útil cuando el manual, la ayuda y la formación tienen responsables propios. |
| [ISO/IEC/IEEE 26514:2022](https://www.iso.org/standard/77451.html) | Diseño y desarrollo de información para usuarios. Útil para definir estructura, contenido y presentación de ayuda y documentación de producto. |
| [ISO/IEC/IEEE 26515:2018](https://www.iso.org/standard/70880.html) | Desarrollo de información para usuarios en entornos ágiles. Útil para mantener la ayuda y las guías al ritmo del producto. |
| [ISO/IEC/IEEE 26513:2017](https://www.iso.org/standard/67417.html) | Revisión y pruebas de la información para usuarios. Útil para comprobar la exactitud y utilidad de manuales y ayuda; la nueva edición está en publicación, pero aún no la sustituye. |
| [ISO/IEC/IEEE 26531:2023](https://www.iso.org/standard/81703.html) | Gestión de contenido para información del ciclo de vida, usuarios y servicios. Útil cuando se reutilizan componentes documentales y se gobiernan sus versiones y publicaciones. |

Las normas 26511, 26513, 26514 y 26515 se centran en la **información para usuarios**; 26531 también aborda la gestión de contenido del ciclo de vida y de los servicios. Ninguna sustituye a 15289 para los elementos de información del ciclo de vida ni a 29148 para requisitos.

## 6. Seguridad, componentes, servicio y continuidad

| Edición publicada | Alcance y caso de uso |
|---|---|
| [ISO/IEC 27000:2026](https://www.iso.org/standard/27000) | Panorama de los sistemas de gestión de seguridad de la información y relación entre normas de la familia. Su edición 2026 se centra en conceptos y relaciones. |
| [ISO/IEC 27001:2022](https://www.iso.org/standard/27001) | Requisitos de un sistema de gestión de seguridad de la información. Útil cuando el proyecto forma parte de un programa de gestión de riesgos y controles; tiene [enmienda de 2024](https://www.iso.org/standard/88435.html). |
| [ISO/IEC 27002:2022](https://www.iso.org/standard/75652.html) | Guía de controles de seguridad. Útil para derivar controles de acceso, protección de activos e incidentes; **no es una norma de certificación**. |
| [ISO/IEC 27005:2022](https://www.iso.org/standard/80585.html) | Gestión de riesgos de seguridad de la información. Útil para identificar, evaluar y tratar riesgos que originan requisitos de seguridad. |
| [ISO/IEC 27034-1:2011](https://www.iso.org/standard/44378.html) | Conceptos de seguridad de aplicaciones. Útil para incorporar seguridad al desarrollo y mantenimiento de aplicaciones. |
| [ISO/IEC 27035-1:2023](https://www.iso.org/standard/78973.html) | Principios y proceso de gestión de incidentes de seguridad. Útil para documentar detección, respuesta y aprendizaje posterior. |
| [ISO/IEC 29147:2018](https://www.iso.org/standard/72311.html) | Divulgación de vulnerabilidades. Útil para definir la recepción y comunicación de hallazgos de seguridad. |
| [ISO/IEC 30111:2019](https://www.iso.org/standard/69725.html) | Tratamiento de vulnerabilidades notificadas. Útil para documentar análisis, corrección y seguimiento de fallos de seguridad. |
| [ISO/IEC 27036-3:2023](https://www.iso.org/standard/82890.html) | Seguridad de la cadena de suministro de hardware, software y servicios. Útil para requisitos y controles sobre dependencias y proveedores. |
| [ISO/IEC 5962:2021](https://www.iso.org/standard/81870.html) | Especificación SPDX 2.2.1 para intercambio de datos de componentes de software. Útil para SBOM, licencias y procedencia; la edición SPDX 3.0 está [en publicación](https://www.iso.org/standard/93810.html), aún no publicada a esta fecha. |
| [ISO/IEC 20000-1:2018](https://www.iso.org/standard/70636.html) | Requisitos del sistema de gestión de servicios. Útil al formalizar diseño, transición, prestación y mejora del servicio; tiene enmienda de 2024. |
| [ISO 22301:2019](https://www.iso.org/standard/75106.html) | Requisitos del sistema de gestión de continuidad del negocio. Útil para planificar respuesta y recuperación ante interrupciones; tiene enmienda de 2024. |
| [ISO/IEC 27031:2025](https://www.iso.org/standard/27031) | Preparación de las TIC para la continuidad del negocio. Útil para conectar dependencias tecnológicas, restauración y objetivos de recuperación. |

Las normas de **gestión** (27001, 20000-1 y 22301) se aplican a un sistema de gestión de la organización; citar sus números en una SRS no demuestra conformidad ni certificación. **OpenAPI, AsyncAPI, WSDL, ADR, RACI y C4** pertenecen a otros organismos o convenciones: no son normas ISO por aparecer en el mismo glosario.

## Criterio de selección para un proyecto

1. Empieza por **12207 o 15288**, **15289** y **29148** si necesitas una cadena completa desde procesos hasta requisitos y documentación.
2. Añade **42010** para arquitectura, **25010/25019/25030** para calidad y **29119-2/3/4** para pruebas cuando esas áreas requieran una referencia formal.
3. Usa las normas de seguridad, accesibilidad, información para usuarios, servicio y continuidad según el riesgo y las obligaciones reales del proyecto.
4. Antes de declarar conformidad, lee el texto normativo completo de la edición aplicable, sus enmiendas y las cláusulas de adaptación; este inventario se basa en las fichas y resúmenes públicos de ISO.
