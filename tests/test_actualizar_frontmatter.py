"""Pruebas del script de metadatos de este ejercicio."""

from __future__ import annotations

import importlib.util
import io
import os
import re
import tempfile
import time
import unittest
from contextlib import redirect_stdout
from datetime import datetime, timezone
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import patch


SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "actualizar_frontmatter.py"
SPEC = importlib.util.spec_from_file_location("actualizar_frontmatter", SCRIPT)
assert SPEC is not None and SPEC.loader is not None
frontmatter = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(frontmatter)

CREATION = "2026-10-20 08:30:00.000000000 +0200"
MODIFIED = "2026-10-22 10:47:19.114164300 +0200"


class FrontmatterTests(unittest.TestCase):
    def setUp(self) -> None:
        self.temporary = tempfile.TemporaryDirectory()
        self.addCleanup(self.temporary.cleanup)
        self.root = Path(self.temporary.name)
        self.catalog = {"nota.md": ("Describe una nota de prueba.", ["javascript", "javascript/pruebas/nota"])}

    def execute(self, mode: str):
        with redirect_stdout(io.StringIO()):
            return frontmatter.run(self.root, mode, self.catalog)

    def test_apply_preserves_body_inode_mtime_and_is_idempotent(self) -> None:
        note = self.root / "nota.md"
        original = b"# Nota\n\nContenido.\n\n---\n"
        note.write_bytes(original)
        before = note.stat()
        for suffix in ("html", "css", "js"):
            (self.root / f"codigo.{suffix}").write_text("sin cambios", encoding="utf-8")

        with patch.object(frontmatter, "read_times", return_value=(CREATION, MODIFIED, [])):
            dry, _ = self.execute("dry-run")
            self.assertEqual(dry["actualizados"], 1)
            self.assertEqual(note.read_bytes(), original)
            applied, _ = self.execute("apply")
            self.assertEqual(applied["actualizados"], 1)
            checked, _ = self.execute("check")
            self.assertEqual(checked["correctos"], 1)
            second, _ = self.execute("apply")
            self.assertEqual(second["actualizados"], 0)

        self.assertEqual(note.stat().st_ino, before.st_ino)
        self.assertEqual(note.stat().st_mtime_ns, before.st_mtime_ns)
        self.assertTrue(note.read_bytes().endswith(original))
        self.assertIn(b'modified: "2026-10-22 10:47:19.114164300 +0200"', note.read_bytes())
        for suffix in ("html", "css", "js"):
            self.assertEqual((self.root / f"codigo.{suffix}").read_text(), "sin cambios")

    def test_file_option_updates_only_the_selected_markdown(self) -> None:
        selected = self.root / "nota.md"
        other = self.root / "otra.md"
        selected.write_text("# Nota\n", encoding="utf-8")
        other.write_text("# Otra nota\n", encoding="utf-8")
        original_other = other.read_bytes()
        other_mtime = other.stat().st_mtime_ns
        self.catalog["otra.md"] = (
            "Describe otra nota.", ["javascript", "javascript/pruebas/otra"],
        )

        with patch.object(frontmatter, "CATALOG", self.catalog):
            with patch.object(frontmatter, "read_times", return_value=(CREATION, MODIFIED, [])):
                with patch("sys.argv", ["actualizar_frontmatter.py", "--root", str(self.root), "--apply", "--file", "nota.md"]):
                    with redirect_stdout(io.StringIO()) as output:
                        result = frontmatter.main()

        self.assertEqual(result, 0)
        self.assertIn("ACTUALIZADO nota.md", output.getvalue())
        self.assertNotIn("otra.md", output.getvalue())
        self.assertIn("name: \"nota.md\"", selected.read_text(encoding="utf-8"))
        self.assertEqual(other.read_bytes(), original_other)
        self.assertEqual(other.stat().st_mtime_ns, other_mtime)

    def test_file_option_rejects_paths_outside_root(self) -> None:
        (self.root / "nota.md").write_text("# Nota\n", encoding="utf-8")
        with self.assertRaises(ValueError):
            frontmatter.select_file(self.root, Path("../nota.md"))
        with self.assertRaises(ValueError):
            frontmatter.select_file(self.root, Path("/tmp/nota.md"))
        alias = self.root / "alias.md"
        alias.symlink_to(self.root / "nota.md")
        with self.assertRaises(ValueError):
            frontmatter.select_file(self.root, Path("alias.md"))
        subdir = self.root / "subdir"
        subdir.mkdir()
        (subdir / "nota.md").write_text("# Otra nota\n", encoding="utf-8")
        (self.root / "carpeta_alias").symlink_to(subdir, target_is_directory=True)
        with self.assertRaises(ValueError):
            frontmatter.select_file(self.root, Path("carpeta_alias/nota.md"))

    def test_existing_frontmatter_keeps_other_keys_comments_and_status(self) -> None:
        note = self.root / "nota.md"
        note.write_text(
            "---\ntitle: Otra clave\n# Comentario\nstatus: completed\n"
            "tags:\n  - javascript\n  - javascript/pruebas/existente\n---\n"
            "\n# Nota\n",
            encoding="utf-8",
        )
        with patch.object(frontmatter, "read_times", return_value=(CREATION, MODIFIED, [])):
            self.execute("apply")
            checked, _ = self.execute("check")
        content = note.read_text(encoding="utf-8")
        self.assertEqual(checked["correctos"], 1)
        self.assertIn("title: Otra clave", content)
        self.assertIn("# Comentario", content)
        self.assertIn("status: completed", content)
        self.assertIn("  - javascript/pruebas/existente", content)
        self.assertEqual(content.count("  - javascript\n"), 1)
        self.assertTrue(content.endswith("\n# Nota\n"))

    def test_empty_document_and_unknown_birthtime(self) -> None:
        note = self.root / "nota.md"
        note.write_bytes(b"")
        with patch.object(frontmatter, "read_times", return_value=(None, MODIFIED, ["birthtime desconocido"])):
            counts, warnings = self.execute("apply")
        self.assertEqual(counts["actualizados"], 1)
        self.assertIn("creation: null", note.read_text())
        self.assertIn("status: not_started", note.read_text())
        self.assertTrue(any("birthtime desconocido" in item for item in warnings))

    def test_placeholder_with_intro_uses_not_started(self) -> None:
        note = self.root / "nota.md"
        note.write_text("# Esquema\n\nAquí se registrarán los pasos.\n", encoding="utf-8")
        self.catalog["nota.md"] = (
            "Documento pendiente de pasos.", ["javascript", "javascript/pruebas/esquema"], "not_started",
        )
        with patch.object(frontmatter, "read_times", return_value=(CREATION, MODIFIED, [])):
            self.execute("apply")
        self.assertIn("status: not_started", note.read_text())

    def test_damaged_frontmatter_is_left_untouched(self) -> None:
        note = self.root / "nota.md"
        original = b"---\nstatus: completed\n# Falta el cierre\n"
        note.write_bytes(original)
        with patch.object(frontmatter, "read_times", return_value=(CREATION, MODIFIED, [])):
            counts, _ = self.execute("apply")
        self.assertEqual(counts["pendientes"], 1)
        self.assertEqual(note.read_bytes(), original)

    def test_linux_stat_unknown_birth_and_command(self) -> None:
        note = self.root / "nota.md"
        note.write_bytes(b"")
        with patch.object(frontmatter.subprocess, "run", return_value=SimpleNamespace(stdout=f"-|{MODIFIED}\n")) as runner:
            birth, modified, warnings = frontmatter.read_times(note, "Linux")
        self.assertIsNone(birth)
        self.assertEqual(modified, MODIFIED)
        self.assertTrue(warnings)
        self.assertEqual(runner.call_args.args[0][:4], ["stat", "-c", "%w|%y", "--"])

    def test_bsd_and_windows_use_their_own_commands(self) -> None:
        note = self.root / "nota.md"
        note.write_bytes(b"")
        seconds = int(note.stat().st_mtime)
        with patch.object(frontmatter.subprocess, "run", return_value=SimpleNamespace(stdout=f"{seconds}|{seconds}\n")) as runner:
            birth, modified, _ = frontmatter.read_times(note, "Darwin")
        self.assertEqual(runner.call_args.args[0][:3], ["stat", "-f", "%B|%m"])
        self.assertRegex(birth, r"\.\d{9} [+-]\d{4}$")
        self.assertRegex(modified, r"\.\d{9} [+-]\d{4}$")

        ticks = 116_444_736_000_000_000 + seconds * 10_000_000 + 1_141_643
        with patch.object(frontmatter.shutil, "which", return_value="powershell.exe"):
            with patch.object(frontmatter.subprocess, "run", return_value=SimpleNamespace(stdout=f"{ticks}|{ticks}\n")) as runner:
                birth, modified, warnings = frontmatter.read_times(note, "Windows")
        self.assertEqual(runner.call_args.args[0][0], "powershell.exe")
        self.assertIn("FRONTMATTER_TARGET", runner.call_args.kwargs["env"])
        self.assertRegex(birth, r"\.114164300 [+-]\d{4}$")
        self.assertEqual(birth, modified)
        self.assertTrue(any("100 ns" in warning for warning in warnings))

    @unittest.skipUnless(hasattr(time, "tzset"), "tzset no está disponible")
    def test_local_offsets_follow_daylight_saving_and_can_be_negative(self) -> None:
        previous = os.environ.get("TZ")
        try:
            os.environ["TZ"] = "Europe/Madrid"
            time.tzset()
            before = int(datetime(2026, 3, 29, 0, 30, tzinfo=timezone.utc).timestamp())
            after = int(datetime(2026, 3, 29, 1, 30, tzinfo=timezone.utc).timestamp())
            self.assertTrue(frontmatter.format_epoch(before).endswith("+0100"))
            self.assertTrue(frontmatter.format_epoch(after).endswith("+0200"))
            os.environ["TZ"] = "UTC8"
            time.tzset()
            self.assertTrue(frontmatter.format_epoch(after).endswith("-0800"))
        finally:
            if previous is None:
                os.environ.pop("TZ", None)
            else:
                os.environ["TZ"] = previous
            time.tzset()


if __name__ == "__main__":
    unittest.main()
