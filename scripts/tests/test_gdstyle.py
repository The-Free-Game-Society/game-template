"""Tests for the gdstyle binary wrapper. Run with unittest discovery."""

import hashlib
import io
import sys
import tarfile
import tempfile
import unittest
import zipfile
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import gdstyle


def make_zip():
    buffer = io.BytesIO()
    with zipfile.ZipFile(buffer, "w") as archive:
        archive.writestr("gdstyle.exe", b"binary")
        archive.writestr("../other", b"ignored")
    return buffer.getvalue()


class GdstyleTests(unittest.TestCase):
    def test_platform_aliases_and_unsupported(self):
        self.assertEqual(gdstyle.get_target("Windows", "AMD64"), gdstyle.TARGETS[("Windows", "x86_64")])
        self.assertEqual(gdstyle.get_target("Darwin", "aarch64"), gdstyle.TARGETS[("Darwin", "arm64")])
        with self.assertRaisesRegex(RuntimeError, "Unsupported platform"):
            gdstyle.get_target("Linux", "arm64")

    def test_extract_only_expected_file(self):
        self.assertEqual(gdstyle.extract_executable(make_zip(), "test.zip", "gdstyle.exe"), b"binary")
        buffer = io.BytesIO()
        with tarfile.open(fileobj=buffer, mode="w:gz") as archive:
            member = tarfile.TarInfo("gdstyle")
            member.size = 6
            archive.addfile(member, io.BytesIO(b"binary"))
        self.assertEqual(gdstyle.extract_executable(buffer.getvalue(), "test.tar.gz", "gdstyle"), b"binary")
        with self.assertRaisesRegex(RuntimeError, "Expected one"):
            gdstyle.extract_executable(make_zip(), "test.zip", "missing.exe")

    def test_install_checks_hash_and_reuses_cache_offline(self):
        data = make_zip()
        checksum = hashlib.sha256(data).hexdigest()
        with tempfile.TemporaryDirectory() as directory, patch.object(gdstyle, "CACHE_ROOT", Path(directory)):
            target = ("test.zip", checksum, "gdstyle.exe")
            with patch.object(gdstyle, "get_target", return_value=target), patch.object(
                gdstyle.urllib.request, "urlopen", return_value=io.BytesIO(data)
            ) as download:
                binary = gdstyle.install()
                self.assertEqual(binary.read_bytes(), b"binary")
                download.assert_called_once()
            with patch.object(gdstyle, "get_target", return_value=target), patch.object(
                gdstyle.urllib.request, "urlopen", side_effect=AssertionError("offline")
            ):
                self.assertEqual(gdstyle.install(), binary)

    def test_bad_checksum_does_not_install(self):
        with tempfile.TemporaryDirectory() as directory, patch.object(gdstyle, "CACHE_ROOT", Path(directory)):
            with patch.object(gdstyle, "get_target", return_value=("test.zip", "0" * 64, "gdstyle.exe")), patch.object(
                gdstyle.urllib.request, "urlopen", return_value=io.BytesIO(make_zip())
            ):
                with self.assertRaisesRegex(RuntimeError, "SHA-256 mismatch"):
                    gdstyle.install()
                self.assertEqual(list(Path(directory).iterdir()), [])

    def test_command_forwards_arguments_and_exit_code(self):
        with patch.object(gdstyle, "install", return_value=Path("binary")), patch.object(
            gdstyle.subprocess, "run"
        ) as run:
            run.return_value.returncode = 7
            self.assertEqual(gdstyle.main(["fmt", "--check", "sample.gd"]), 7)
            run.assert_called_once_with(["binary", "fmt", "--check", "sample.gd"], check=False)


if __name__ == "__main__":
    unittest.main()
