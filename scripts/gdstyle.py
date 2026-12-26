"""Install and run the pinned gdstyle release without a Rust toolchain."""

import hashlib
import io
import os
import platform
import subprocess
import sys
import tarfile
import tempfile
import urllib.error
import urllib.request
import zipfile
from pathlib import Path

VERSION = "v0.2.4"
RELEASE_URL = f"https://github.com/atelico/gdstyle/releases/download/{VERSION}"
CACHE_ROOT = Path(__file__).resolve().parents[1] / ".cache" / "gdstyle"
TARGETS = {
    ("Windows", "x86_64"): (
        "x86_64-pc-windows-msvc.zip",
        "44ec79554a442410acef7a80f749465a022c9e045c6e306a341bcae02ff7a4a0",
        "gdstyle.exe",
    ),
    ("Linux", "x86_64"): (
        "x86_64-unknown-linux-gnu.tar.gz",
        "545b3e1e2c1ca6a4bd36262920d1ada0263db156017b835090bd02467f3ee3ab",
        "gdstyle",
    ),
    ("Darwin", "x86_64"): (
        "x86_64-apple-darwin.tar.gz",
        "00fcf3b81f6cdaa1bd44dbc840422cb8b6041cc9009acfdefb5d75e937133d6a",
        "gdstyle",
    ),
    ("Darwin", "arm64"): (
        "aarch64-apple-darwin.tar.gz",
        "7e8227c19b9fad5290cb28bc2ec19ce9e4eb58c5be05d5868506e27479f8fb1a",
        "gdstyle",
    ),
}


def get_target(system, machine):
    machine = machine.lower()
    machine = {"amd64": "x86_64", "aarch64": "arm64"}.get(machine, machine)
    try:
        return TARGETS[(system, machine)]
    except KeyError:
        raise RuntimeError(
            f"Unsupported platform {system}/{machine}. "
            "Use Windows x64, Linux x64, or macOS Intel/Apple Silicon."
        ) from None


def extract_executable(data, archive_name, executable):
    if archive_name.endswith(".zip"):
        with zipfile.ZipFile(io.BytesIO(data)) as archive:
            entries = [item for item in archive.infolist() if item.filename == executable]
            if len(entries) != 1 or entries[0].is_dir():
                raise RuntimeError(f"Expected one {executable} in {archive_name}")
            return archive.read(entries[0])
    with tarfile.open(fileobj=io.BytesIO(data), mode="r:gz") as archive:
        entries = [item for item in archive.getmembers() if item.name == executable]
        if len(entries) != 1 or not entries[0].isfile():
            raise RuntimeError(f"Expected one regular {executable} in {archive_name}")
        with archive.extractfile(entries[0]) as stream:
            return stream.read()


def install():
    suffix, checksum, executable = get_target(platform.system(), platform.machine())
    archive_name = f"gdstyle-{suffix}"
    target_dir = CACHE_ROOT / VERSION / suffix.split(".")[0]
    binary = target_dir / executable
    if binary.is_file() and (os.name == "nt" or os.access(binary, os.X_OK)):
        return binary

    print(f"Downloading {archive_name} ({VERSION})...", file=sys.stderr)
    with urllib.request.urlopen(f"{RELEASE_URL}/{archive_name}", timeout=60) as response:
        data = response.read()
    if hashlib.sha256(data).hexdigest() != checksum:
        raise RuntimeError(f"SHA-256 mismatch for {archive_name}; download rejected.")
    content = extract_executable(data, archive_name, executable)
    if not content:
        raise RuntimeError(f"Empty executable in {archive_name}")

    target_dir.mkdir(parents=True, exist_ok=True)
    temporary = None
    try:
        with tempfile.NamedTemporaryFile(dir=target_dir, delete=False) as stream:
            temporary = Path(stream.name)
            stream.write(content)
        temporary.chmod(0o755)
        os.replace(temporary, binary)
    finally:
        if temporary is not None:
            temporary.unlink(missing_ok=True)
    return binary


def main(args):
    if not args or args[0] not in {"install", "check", "fmt"}:
        print("Usage: python scripts/gdstyle.py {install|check|fmt} [arguments]", file=sys.stderr)
        return 2
    if args[0] == "install" and len(args) != 1:
        print("The install command takes no arguments.", file=sys.stderr)
        return 2
    try:
        binary = install()
        if args[0] == "install":
            print(f"gdstyle {VERSION} ready at {binary}")
            return 0
        return subprocess.run([str(binary), *args], check=False).returncode
    except (OSError, RuntimeError, urllib.error.URLError, tarfile.TarError, zipfile.BadZipFile) as error:
        print(f"gdstyle: {error}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
