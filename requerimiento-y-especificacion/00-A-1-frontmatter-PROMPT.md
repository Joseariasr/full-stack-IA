---
name: "00-A-1-frontmatter-PROMPT.md"
description: "Define el encargo para crear un script Python que gestione el frontmatter de los documentos Markdown."
creation: "2026-12-01 12:28:51.370629362 +0100"
modified: "2026-12-01 12:28:51.370629362 +0100"
status: in_review
tags:
  - javascript
  - javascript/metadatos/frontmatter
---

# Prompt · Frontmatter para los documentos Markdown del proyecto

Actúa como responsable de metadatos y desarrollador de herramientas en Python 3. Crea un script reproducible que añada o actualice el frontmatter de **todos los archivos con extensión `.md` del proyecto, y solo de esos archivos**. Los archivos `.html`, `.css`, `.js` y de cualquier otra extensión quedan fuera: nunca les añadas frontmatter YAML. Respeta las instrucciones del repositorio y no crees commits.

## 1. Inventario y alcance

1. Localiza exclusivamente archivos `.md` desde la raíz del repositorio, con independencia de la carpeta donde estén. Por ejemplo, un documento `.md` dentro de `html/`, `css/` o `js/` sí entra en el inventario; un archivo de código `.html`, `.css` o `.js` en esas mismas carpetas no. Incluye también los archivos Markdown aún no seguidos por Git y los documentos de proyecto en carpetas ocultas. Excluye `.git/`, dependencias instaladas, entornos virtuales y archivos generados. No proceses dos veces un mismo archivo por medio de enlaces simbólicos.
2. Lee las reglas del repositorio antes de modificar archivos. Si alguna prohíbe editar ciertos documentos en la rama actual, respétala y enumera los documentos pendientes para completarlos en la rama permitida. No declares completado el alcance mientras queden archivos pendientes.
3. Usa el nombre, la ubicación y el contenido de cada documento para proponer su descripción y sus etiquetas. No consultes sesiones guardadas ni análisis ajenos para deducirlos.

## 2. Contrato del frontmatter

El frontmatter debe ser YAML válido, estar al principio del archivo, delimitado por una sola pareja de líneas `---` y ser compatible con Obsidian. Debe contener estos campos:

- `name`: nombre real del archivo, **incluida la extensión `.md`**.
- `description`: descripción breve y fiel al contenido, redactada en español. Si el archivo está vacío, usa `Documento pendiente de contenido.`; no inventes un contenido futuro.
- `creation`: fecha de creación del archivo según la marca *birth time* disponible en los metadatos del sistema de archivos. Escríbela como cadena YAML entre comillas, con fecha, hora local, nueve decimales para los segundos y desfase horario, por ejemplo `"2026-10-20 08:30:00.000000000 +0200"`. Si no puede obtenerse, escribe `null` como valor YAML y registra una advertencia.
- `modified`: fecha de la última modificación de datos según los metadatos del sistema de archivos, con el mismo formato que `creation`.
- `status`: exactamente uno de `in_progress`, `not_started`, `on_hold`, `in_review`, `completed`, `archived`, `discarded` o `approved`. Respeta un valor existente si pertenece a esta lista. Si falta, asigna `not_started` a los archivos vacíos o meros marcadores y `in_review` a los demás; informa qué valores se asignaron por defecto. No infieras `completed` ni `approved` por la mera existencia del archivo.
- `tags`: lista YAML de etiquetas de Obsidian, sin el carácter `#`. Añade al menos una etiqueta jerárquica relacionada con el tema específico del archivo, por ejemplo `javascript/dom/selectores` o `javascript/tipos-de-datos/symbol`. Deduce el tema del contenido y, si falta contenido, del nombre y la ruta. Usa minúsculas y guiones para los nombres compuestos, elimina duplicados y conserva las etiquetas existentes que sigan siendo pertinentes. Si el tema no se puede determinar con fundamento, regístralo para revisión en lugar de presentarlo como seguro.

Ejemplo de formato, **con datos ilustrativos que no deben copiarse a otros archivos**:

```yaml
---
name: "conocimiento-array-1.md"
description: "Resume los conceptos básicos de los arrays en JavaScript."
creation: "2026-10-20 08:30:00.000000000 +0200"
modified: "2026-10-22 10:47:19.114164300 +0200"
status: in_review
tags:
  - javascript
  - javascript/arrays/conceptos-basicos
---
```

Si ya existe frontmatter, actualiza esos seis campos sin borrar otras claves, comentarios ni etiquetas pertinentes. Reconoce como frontmatter únicamente el bloque situado al inicio; no confundas separadores `---` del cuerpo con metadatos. Conserva el contenido, los enlaces, los bloques de código, la codificación y los saltos de línea de cada documento. Si el YAML existente es ambiguo o está dañado, no lo sobrescribas a ciegas: informa del archivo y del problema.

## 3. Script Python 3 y fechas

Crea `scripts/actualizar_frontmatter.py` para realizar el inventario, obtener las fechas y actualizar los archivos. El script debe detectar el sistema operativo con `platform.system()` y ejecutar, mediante `subprocess.run` con argumentos separados y sin `shell=True`, el comando apropiado para cada plataforma:

- **Linux con GNU `stat`:** obtiene creación y modificación con `stat -c '%w|%y' -- <ruta>`, que incluye fracciones de segundo y desfase horario. `%w` devuelve `-` cuando no se conoce la creación. Detecta si el `stat` disponible no admite ese formato y trata esa variante de forma explícita; no interpretes su salida como si fuera GNU.
- **macOS/BSD:** usa la variante de `stat -f` y sus campos de nacimiento y modificación (`%B` y `%m`), y recupera la mayor precisión disponible en esa plataforma.
- **Windows:** usa PowerShell y las propiedades `CreationTimeUtc` y `LastWriteTimeUtc` del archivo, pasando la ruta de manera segura; convierte esos valores a la zona horaria local antes de formatearlos.

Usa exactamente el formato `AAAA-MM-DD HH:MM:SS.nnnnnnnnn +HHMM` o `AAAA-MM-DD HH:MM:SS.nnnnnnnnn -HHMM`. El desfase debe corresponder a la zona horaria local **en el instante de cada marca**, incluidos los cambios de horario de verano. No fijes un desfase único para todos los archivos ni conviertas las fechas a UTC con `Z`.

Conserva los nanosegundos que proporcione el sistema. Si una plataforma ofrece menos precisión, completa con ceros los decimales restantes y advierte de esa limitación; esos ceros no representan precisión real.

**Advierte expresamente** que algunos sistemas de archivos o configuraciones de Linux no exponen la fecha de creación del inodo a través de `stat`. Si falta o es inválida, deja `creation: null`; no la sustituyas por `ctime`, `mtime`, una fecha de Git ni la fecha actual. Distingue la creación del archivo en este sistema de la fecha de creación original de su contenido.

Recoge las marcas temporales **antes** de escribir cada archivo. Como la propia escritura del frontmatter cambiaría `mtime`, conserva el inodo y restaura la marca de modificación original después de una edición que solo afecte a metadatos; documenta esta decisión. No reemplaces el archivo por otro inodo, ya que eso podría alterar su fecha de creación. Protege el contenido frente a una escritura fallida y conserva los permisos. Si el archivo cambia desde la lectura inicial por otro proceso, vuelve a evaluarlo antes de escribir.

Ofrece `--dry-run`, `--apply` y `--check`: el modo por defecto muestra los cambios previstos sin escribir; `--apply` los realiza; `--check` informa de frontmatters ausentes, inválidos o desactualizados y devuelve un código de salida distinto de cero cuando existan. La segunda ejecución de `--apply` sobre archivos sin cambios debe ser idempotente.

## 4. Ejecución y comprobación

1. Prueba el script con archivos temporales que cubran: ausencia de frontmatter, frontmatter válido, otras claves YAML, separadores en el cuerpo, archivo vacío, fecha de creación desconocida, rutas con espacios, fallo de un comando, preservación de `mtime` e idempotencia. Verifica nueve decimales, desfases positivos y negativos, y fechas a ambos lados de un cambio de horario de verano. Comprueba expresamente que los archivos `.html`, `.css` y `.js` quedan intactos, incluso cuando comparten carpeta con documentos `.md`. Comprueba también la selección de comandos por sistema operativo mediante pruebas simuladas cuando no dispongas de cada plataforma.
2. Ejecuta primero `--dry-run`, revisa el inventario y los casos ambiguos, y después `--apply` sobre los archivos permitidos. Ejecuta `--check` al terminar.
3. Resume cuántos archivos se actualizaron, cuántos ya estaban correctos y cuántos quedaron pendientes; enumera las fechas de creación no disponibles y los estados asignados por defecto. Muestra ejemplos representativos del frontmatter final y cualquier límite de portabilidad detectado. No afirmes que todos los archivos quedaron actualizados si hubo exclusiones o errores.
