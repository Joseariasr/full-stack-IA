#!/usr/bin/env python3
"""Añade y comprueba frontmatter en los Markdown de este ejercicio."""

from __future__ import annotations

import argparse
import difflib
import json
import os
import platform
import re
import shutil
import subprocess
import sys
import tempfile
from datetime import datetime, timezone
from pathlib import Path


ROOT = Path(__file__).resolve().parent.parent
FIELDS = {"name", "description", "creation", "modified", "status", "tags"}
STAT_DATE = re.compile(r"^\d{4}-\d{2}-\d{2} \d{2}:\d{2}:\d{2}\.\d{9} [+-]\d{4}$")
KEY = re.compile(r"^([A-Za-z_][A-Za-z_0-9-]*):(?:[ \t]*(.*))?$")
VALID_STATUS = {
    "in_progress", "not_started", "on_hold", "in_review",
    "completed", "archived", "discarded", "approved",
}
EXCLUDED_DIRS = {".git", "node_modules", ".venv", "venv", "__pycache__", "dist", "build"}

# Descripciones y temas comprobados contra el contenido de estos documentos.
# Un Markdown nuevo queda pendiente hasta añadir aquí sus metadatos: no se inventan.
CATALOG = {
    "2026-12-01-estado-y-continuacion.md": (
        "Resume el estado del ejercicio y ofrece un prompt acotado para reanudarlo en otra sesión.",
        ["javascript", "javascript/calculadora/continuacion"],
    ),
    "docs/index.md": (
        "Adapta el plan documental ligero al ejercicio de la calculadora y enlaza sus fuentes vigentes.",
        ["javascript", "javascript/calculadora/documentacion"],
    ),
    "kb/glosario-siglas-especificacion-software.md": (
        "Explica siglas de especificación y documentación de software con sus usos habituales.",
        ["javascript", "javascript/documentacion/glosario"],
    ),
    "kb/normas-iso-relacionadas-especificacion-software.md": (
        "Inventaría normas ISO vigentes relacionadas con requisitos, calidad, pruebas y documentación.",
        ["javascript", "javascript/documentacion/normas-iso"],
    ),
    "kb/plan-implantacion-documentacion-software.md": (
        "Presenta alternativas para implantar documentación de software y su aplicación al ejercicio.",
        ["javascript", "javascript/documentacion/planificacion"],
    ),
    "requerimiento-y-especificacion/00-A-1-frontmatter-PROMPT.md": (
        "Define el encargo para crear un script Python que gestione el frontmatter de los documentos Markdown.",
        ["javascript", "javascript/metadatos/frontmatter"],
    ),
    "requerimiento-y-especificacion/00-B-1-esquema-de-pasos-seguidos-PROMPT.md": (
        "Indica cómo crear o actualizar el esquema verificable de pasos seguidos en el ejercicio.",
        ["javascript", "javascript/planificacion/esquema-de-pasos"],
    ),
    "requerimiento-y-especificacion/00-B-2-esquema-de-pasos-seguidos.md": (
        "Registra los pasos documentados del ejercicio y distingue las fases de desarrollo pendientes.",
        ["javascript", "javascript/planificacion/esquema-de-pasos"],
    ),
    "requerimiento-y-especificacion/00-C-1-diagrama-de-pasos-seguidos-PROMPT.md": (
        "Indica cómo crear o actualizar el diagrama Mermaid de los pasos seguidos en el ejercicio.",
        ["javascript", "javascript/planificacion/diagrama-de-pasos"],
    ),
    "requerimiento-y-especificacion/00-C-2-diagrama-de-pasos-seguidos.md": (
        "Representa en Mermaid los pasos documentados del ejercicio y las fases pendientes.",
        ["javascript", "javascript/planificacion/diagrama-de-pasos"],
    ),
    "requerimiento-y-especificacion/01-requerimiento.md": (
        "Plantea una calculadora Node.js con cuatro operaciones, manejo de errores y pruebas de tres tipos.",
        ["javascript", "javascript/calculadora/requerimientos"],
    ),
    "requerimiento-y-especificacion/02-prompt-para-especificacion.md": (
        "Recoge el prompt original para analizar el requerimiento y preparar una especificación con roles y criterios de arquitectura.",
        ["javascript", "javascript/calculadora/especificacion"],
    ),
    "requerimiento-y-especificacion/03-roles-analisis.md": (
        "Explica y justifica los roles aplicados al análisis del requerimiento de la calculadora.",
        ["javascript", "javascript/calculadora/analisis"],
    ),
    "requerimiento-y-especificacion/04-roles-desarrolla.md": (
        "Propone y justifica los roles para desarrollar la calculadora tras acordar los requisitos y la arquitectura.",
        ["javascript", "javascript/calculadora/desarrollo"],
    ),
    "requerimiento-y-especificacion/05-prompt-mejorado.md": (
        "Guía la elaboración de la especificación de la calculadora mediante preguntas, pruebas y aprobación de la arquitectura.",
        ["javascript", "javascript/calculadora/especificacion"],
    ),
}


class FrontmatterError(Exception):
    """El archivo requiere revisión manual y no debe modificarse."""


def format_epoch(seconds: int, nanoseconds: int = 0) -> str:
    moment = datetime.fromtimestamp(seconds, tz=timezone.utc).astimezone()
    return f"{moment:%Y-%m-%d %H:%M:%S}.{nanoseconds:09d} {moment:%z}"


def read_times(path: Path, system: str | None = None) -> tuple[str | None, str, list[str]]:
    """Obtiene birthtime y mtime con el comando correspondiente al sistema."""
    system = system or platform.system()
    warnings: list[str] = []
    try:
        if system == "Linux":
            result = subprocess.run(
                ["stat", "-c", "%w|%y", "--", str(path)],
                check=True, capture_output=True, text=True,
            ).stdout.strip()
            fields = result.split("|", 1)
            if len(fields) != 2 or not STAT_DATE.fullmatch(fields[1]):
                raise FrontmatterError("la variante de stat no ofrece el formato GNU esperado")
            birth = fields[0]
            if birth == "-":
                birth = None
                warnings.append("fecha de creación no disponible en stat")
            elif not STAT_DATE.fullmatch(birth):
                raise FrontmatterError("fecha de creación de stat inválida")
            return birth, fields[1], warnings

        if system in {"Darwin", "FreeBSD", "OpenBSD", "NetBSD"}:
            result = subprocess.run(
                ["stat", "-f", "%B|%m", str(path.resolve())],
                check=True, capture_output=True, text=True,
            ).stdout.strip()
            birth_raw, modified_raw = result.split("|", 1)
            birth_seconds, modified_seconds = int(birth_raw), int(modified_raw)
            details = path.stat()
            modified_nanos = details.st_mtime_ns % 1_000_000_000
            birth_nanos = getattr(details, "st_birthtime_ns", None)
            if birth_nanos is None:
                warnings.append("birthtime solo disponible con precisión de segundos")
                birth_fraction = 0
            else:
                birth_fraction = birth_nanos % 1_000_000_000
            birth = format_epoch(birth_seconds, birth_fraction) if birth_seconds > 0 else None
            if birth is None:
                warnings.append("fecha de creación no disponible en stat")
            return birth, format_epoch(modified_seconds, modified_nanos), warnings

        if system == "Windows":
            executable = shutil.which("pwsh") or shutil.which("powershell.exe") or shutil.which("powershell")
            if executable is None:
                raise FrontmatterError("PowerShell no está disponible")
            command = (
                "$f = Get-Item -LiteralPath $env:FRONTMATTER_TARGET; "
                "[Console]::WriteLine($f.CreationTimeUtc.ToFileTimeUtc().ToString() + '|' + "
                "$f.LastWriteTimeUtc.ToFileTimeUtc().ToString())"
            )
            environment = os.environ.copy()
            environment["FRONTMATTER_TARGET"] = str(path)
            result = subprocess.run(
                [executable, "-NoProfile", "-NonInteractive", "-Command", command],
                check=True, capture_output=True, text=True, env=environment,
            ).stdout.strip()
            birth_raw, modified_raw = result.split("|", 1)
            ticks_per_second = 10_000_000
            unix_epoch_ticks = 116_444_736_000_000_000

            def from_ticks(raw: str) -> str | None:
                ticks = int(raw) - unix_epoch_ticks
                if ticks <= 0:
                    return None
                seconds, remainder = divmod(ticks, ticks_per_second)
                return format_epoch(seconds, remainder * 100)

            birth, modified = from_ticks(birth_raw), from_ticks(modified_raw)
            if modified is None:
                raise FrontmatterError("fecha de modificación de PowerShell inválida")
            if birth is None:
                warnings.append("fecha de creación no disponible en PowerShell")
            warnings.append("PowerShell ofrece precisión de 100 ns; los dos últimos decimales son cero")
            return birth, modified, warnings

        raise FrontmatterError(f"sistema operativo no admitido: {system}")
    except (OSError, ValueError, subprocess.CalledProcessError) as error:
        raise FrontmatterError(f"no se pudieron obtener las fechas mediante stat/PowerShell: {error}") from error


def split_document(data: bytes) -> tuple[bytes, list[str], bytes, bytes, bool]:
    """Separa BOM, cabecera y cuerpo sin modificar los bytes del cuerpo."""
    bom = b"\xef\xbb\xbf" if data.startswith(b"\xef\xbb\xbf") else b""
    rest = data[len(bom):]
    newline = b"\r\n" if b"\r\n" in rest else b"\n"
    lines = rest.splitlines(keepends=True)
    if not lines or lines[0].rstrip(b"\r\n") != b"---":
        return bom, [], rest, newline, False
    for index in range(1, len(lines)):
        if lines[index].rstrip(b"\r\n") == b"---":
            try:
                header = b"".join(lines[1:index]).decode("utf-8").splitlines()
            except UnicodeDecodeError as error:
                raise FrontmatterError("el frontmatter no está codificado en UTF-8") from error
            return bom, header, b"".join(lines[index + 1:]), newline, True
    raise FrontmatterError("el frontmatter inicial no tiene cierre")


def unquote(value: str) -> str:
    value = value.strip()
    if len(value) >= 2 and value[0] == value[-1] == '"':
        try:
            return json.loads(value)
        except json.JSONDecodeError as error:
            raise FrontmatterError("cadena YAML con comillas inválida") from error
    if len(value) >= 2 and value[0] == value[-1] == "'":
        return value[1:-1].replace("''", "'")
    return value


def parse_existing(lines: list[str]) -> tuple[str | None, list[str], list[str]]:
    """Conserva las claves ajenas; rechaza estructuras difíciles de modificar."""
    blocks: list[tuple[str | None, list[str]]] = []
    seen: set[str] = set()
    for line in lines:
        match = KEY.match(line)
        if match:
            key = match.group(1)
            if key in seen:
                raise FrontmatterError(f"clave YAML duplicada: {key}")
            seen.add(key)
            blocks.append((key, [line]))
        elif blocks:
            blocks[-1][1].append(line)
        elif line.strip() == "" or line.lstrip().startswith("#"):
            blocks.append((None, [line]))
        else:
            raise FrontmatterError("estructura YAML inicial no reconocida")

    status: str | None = None
    tags: list[str] = []
    extras: list[str] = []
    for key, block in blocks:
        if key not in FIELDS:
            extras.extend(block)
            continue
        first = KEY.match(block[0])
        assert first is not None
        value = (first.group(2) or "").strip()
        continuations = [line for line in block[1:] if line.strip() and not line.lstrip().startswith("#")]
        comments = [line for line in block[1:] if line.lstrip().startswith("#")]
        extras.extend(comments)
        if " #" in value:
            raise FrontmatterError(f"comentario en línea junto a {key}; requiere revisión")
        if key == "status":
            if continuations:
                raise FrontmatterError("status multilínea no admitido")
            status = unquote(value)
            if status not in VALID_STATUS:
                raise FrontmatterError(f"status no reconocido: {status}")
        elif key == "tags":
            if value and value != "[]":
                if not (value.startswith("[") and value.endswith("]")):
                    raise FrontmatterError("formato de tags no reconocido")
                tags.extend(unquote(item) for item in value[1:-1].split(",") if item.strip())
            for line in continuations:
                match = re.match(r"^\s+-\s+(.+?)\s*$", line)
                if match is None:
                    raise FrontmatterError("lista de tags no reconocida")
                tags.append(unquote(match.group(1)))
        elif continuations or value in {">", "|", ">-", "|-"}:
            raise FrontmatterError(f"valor multilínea de {key}; requiere revisión")
    return status, tags, extras


def render_document(
    path: Path, data: bytes, creation: str | None, modified: str,
    description: str, catalog_tags: list[str], status_hint: str | None = None,
) -> tuple[bytes, str | None]:
    bom, old_header, body, newline, had_header = split_document(data)
    try:
        body_text = body.decode("utf-8")
    except UnicodeDecodeError as error:
        raise FrontmatterError("el documento no está codificado en UTF-8") from error
    status, old_tags, extras = parse_existing(old_header)
    default_status = None
    if status is None:
        default_status = status_hint or ("not_started" if not body_text.strip() else "in_review")
        status = default_status
    tags = list(dict.fromkeys([*catalog_tags, *old_tags]))
    if any(not tag or "#" in tag or " " in tag for tag in tags):
        raise FrontmatterError("alguna etiqueta no tiene un formato seguro para Obsidian")
    lines = [
        "---",
        f"name: {json.dumps(path.name, ensure_ascii=False)}",
        f"description: {json.dumps(description, ensure_ascii=False)}",
        f"creation: {json.dumps(creation) if creation is not None else 'null'}",
        f"modified: {json.dumps(modified)}",
        f"status: {status}",
        "tags:",
        *(f"  - {tag}" for tag in tags),
        *extras,
        "---",
    ]
    header = newline.join(line.encode("utf-8") for line in lines) + newline
    if not had_header and body:
        header += newline
    return bom + header + body, default_status


def write_in_place(path: Path, original: bytes, updated: bytes, before: os.stat_result) -> None:
    """Mantiene el inodo y mtime; guarda una copia recuperable durante la escritura."""
    backup_path: Path | None = None
    backup_can_be_removed = False
    try:
        with tempfile.NamedTemporaryFile(
            mode="wb", prefix=".frontmatter-backup-", suffix=".bak",
            dir=path.parent, delete=False,
        ) as backup:
            backup_path = Path(backup.name)
            backup.write(original)
            backup.flush()
            os.fsync(backup.fileno())

        current = path.stat()
        if (current.st_dev, current.st_ino, current.st_size, current.st_mtime_ns) != (
            before.st_dev, before.st_ino, before.st_size, before.st_mtime_ns
        ) or path.read_bytes() != original:
            raise FrontmatterError("el archivo cambió durante el análisis")
        with path.open("r+b") as target:
            target.seek(0)
            target.write(updated)
            target.truncate()
            target.flush()
            os.fsync(target.fileno())
        os.utime(path, ns=(before.st_atime_ns, before.st_mtime_ns))
        backup_can_be_removed = True
    except Exception:
        if backup_path is not None and path.exists() and path.read_bytes() != original:
            with path.open("r+b") as target:
                target.seek(0)
                target.write(original)
                target.truncate()
                target.flush()
                os.fsync(target.fileno())
            os.utime(path, ns=(before.st_atime_ns, before.st_mtime_ns))
        backup_can_be_removed = True
        raise
    finally:
        if backup_can_be_removed and backup_path is not None and backup_path.exists():
            backup_path.unlink()


def inventory(root: Path) -> list[Path]:
    return sorted(
        path for path in root.rglob("*.md")
        if path.is_file() and not path.is_symlink()
        and not any(part in EXCLUDED_DIRS for part in path.relative_to(root).parts[:-1])
    )


def select_file(root: Path, relative_file: Path) -> Path:
    """Selecciona un único Markdown existente dentro del ámbito permitido."""
    if relative_file.is_absolute() or ".." in relative_file.parts:
        raise ValueError("--file debe ser una ruta relativa dentro de --root")
    path = root
    for part in relative_file.parts:
        path /= part
        if path.is_symlink():
            raise ValueError("--file no puede apuntar a un enlace ni salir de --root")
    resolved = path.resolve()
    if not resolved.is_relative_to(root):
        raise ValueError("--file no puede apuntar a un enlace ni salir de --root")
    if resolved.suffix != ".md" or not resolved.is_file():
        raise ValueError("--file debe señalar un archivo .md existente")
    if any(part in EXCLUDED_DIRS for part in resolved.relative_to(root).parts[:-1]):
        raise ValueError("--file apunta a una carpeta excluida")
    return resolved


def run(
    root: Path, mode: str, catalog: dict | None = None,
    relative_file: Path | None = None,
) -> tuple[dict[str, int], list[str]]:
    root = root.resolve()
    catalog = CATALOG if catalog is None else catalog
    counts = {"actualizados": 0, "correctos": 0, "pendientes": 0}
    warnings: list[str] = []
    paths = [select_file(root, relative_file)] if relative_file is not None else inventory(root)
    for path in paths:
        relative = path.relative_to(root).as_posix()
        if relative not in catalog:
            counts["pendientes"] += 1
            print(f"PENDIENTE {relative}: faltan descripción y etiquetas verificadas")
            continue
        description, tags, *status_hints = catalog[relative]
        status_hint = status_hints[0] if status_hints else None
        try:
            before = path.stat()
            data = path.read_bytes()
            creation, modified, time_warnings = read_times(path)
            updated, default_status = render_document(
                path, data, creation, modified, description, tags, status_hint,
            )
            for warning in time_warnings:
                warnings.append(f"{relative}: {warning}")
            if default_status:
                warnings.append(f"{relative}: status asignado por defecto: {default_status}")
            if updated == data:
                counts["correctos"] += 1
                print(f"OK        {relative}")
            else:
                if mode == "apply":
                    write_in_place(path, data, updated, before)
                counts["actualizados"] += 1
                print(f"{'CAMBIAR' if mode == 'dry-run' else 'FALTA' if mode == 'check' else 'ACTUALIZADO'} {relative}")
                if mode == "dry-run":
                    before_lines = data.decode("utf-8-sig").splitlines(keepends=True)
                    after_lines = updated.decode("utf-8-sig").splitlines(keepends=True)
                    sys.stdout.writelines(difflib.unified_diff(
                        before_lines, after_lines,
                        fromfile=f"antes/{relative}", tofile=f"después/{relative}",
                    ))
        except (FrontmatterError, OSError) as error:
            counts["pendientes"] += 1
            print(f"PENDIENTE {relative}: {error}")
    print("Resumen:", ", ".join(f"{key}={value}" for key, value in counts.items()))
    for warning in warnings:
        print(f"AVISO {warning}")
    return counts, warnings


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    modes = parser.add_mutually_exclusive_group()
    modes.add_argument("--dry-run", action="store_true", help="muestra cambios sin escribir (predeterminado)")
    modes.add_argument("--apply", action="store_true", help="actualiza los archivos")
    modes.add_argument("--check", action="store_true", help="falla si hay metadatos pendientes")
    parser.add_argument("--root", type=Path, default=ROOT, help="carpeta a procesar")
    parser.add_argument("--file", type=Path, help="procesa solo este .md, con ruta relativa a --root")
    args = parser.parse_args()
    mode = "apply" if args.apply else "check" if args.check else "dry-run"
    root = args.root.resolve()
    if not root.is_dir():
        parser.error(f"no existe la carpeta: {root}")
    try:
        counts, _ = run(root, mode, relative_file=args.file)
    except ValueError as error:
        parser.error(str(error))
    return int(counts["pendientes"] > 0 or mode == "check" and counts["actualizados"] > 0)


if __name__ == "__main__":
    sys.exit(main())
