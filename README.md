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

2. Optional recommended software:
   - Editor: [VSCode](https://code.visualstudio.com/) full IDE with advanced functionality compared to the Godot Editor (but needs to be configured properly with the [GDScript Formatter and Linter Extension](https://marketplace.visualstudio.com/items?itemName=EddieDover.gdscript-formatter-linter) ?)
   - Check lint with `python scripts/gdstyle.py check project/`.
   - Format with `python scripts/gdstyle.py fmt project/` or check formatting with `python scripts/gdstyle.py fmt --check project/`.

3. Optional GUT (Godot Unit Testing) addon:
   - The automation expects optional GUT tests to be found in `project/tests/unit/`

## Important programming notes

- The pre-commit hooks format and lint GDScript using gdstyle. Formatting can change files during a commit, requiring you to stage the changes and retry.
- We will use Tabs for indentation ( it's being enforced by our Formatter )
- We will store all assets (art, audio) in `project/assets/`
- Assets that come with a custom license, for example google fonts, cannot be stored in the default assets folder as it already contains a license that covers all the sub folders as well
