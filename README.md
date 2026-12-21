# ProjectTemplate

## License

This project is dual-licensed:

- `CC BY-NC-SA 4.0` for all assets
- `MIT` for everything else

## Programming automation & tools

Install Git, Git LFS, and Python 3.9 or newer before running setup. Setup downloads the pinned gdstyle binary into a local cache and verifies its checksum. No Rust installation or global gdstyle installation is needed.

1. Clone the repo, and run the setup scripts:
   1. Linux:

   ```
   bash setup.sh
   ```

   1. Windows:

   ```
   setup.bat
   ```

2. Run gdstyle through the shared wrapper.
   - Check lint with `python scripts/gdstyle.py check project/`.
   - Format with `python scripts/gdstyle.py fmt project/` or check formatting with `python scripts/gdstyle.py fmt --check project/`.
   - On systems where Python 3 is named `python3`, use that command instead.

Windows x64, Linux x64, and macOS Intel/Apple Silicon are supported. The first run needs internet access. Later runs reuse the cached binary, including in CI. The version and release checksums are maintained together in `scripts/gdstyle.py`.

## Important programming notes

- The pre-commit hooks format and lint GDScript using gdstyle. Formatting can change files during a commit, requiring you to stage the changes and retry.
- We will use Tabs for indentation ( it's being enforced by our Formatter )
- We will store all assets (art, audio) in `project/assets/`
- Assets that come with a custom license, for example google fonts, cannot be stored in the default assets folder as it already contains a license that covers all the sub folders as well
