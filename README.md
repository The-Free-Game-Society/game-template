# ProjectTemplate

## License

This project is dual-licensed:

- `CC BY-NC-SA 4.0` for all assets
- `MIT` for everything else

## Setup

Install Git and Python 3.9 or newer before running setup.

Clone the repo, and run the setup scripts:

Windows
```
setup.bat
```

Linux
```
bash setup.sh
```


## Working with an IDE

The project comes with an addon for the Godot Editor that handles formatting and linting automatically. If you aren't using the Editor you'll have to run those manually.

- Check lint with `python scripts/gdstyle.py check project/`.
- Format with `python scripts/gdstyle.py fmt project/` or check formatting with `python scripts/gdstyle.py fmt --check project/`.

## Contributing

- Join our Github organization by triggering an invite via [this form](https://tally.so/r/RWDBlv). You have to accept the invite that'll be sent to your email address.
- You won't have write access to any repository until an admin has added you to the programming team
- When you contribute to a repository you have to clone it, create a branch and then submit your changes via a Pull Request
- That PR will run some checks that may take a few minutes. Once they've passed a code review is usually required before the PR gets merged 

## Important programming notes

- The pre-commit hooks format and lint GDScript using gdstyle. Formatting can change files during a commit, requiring you to stage the changes and retry.
- We will use Tabs for indentation (it's being enforced by our Formatter)
- Optional GUT (Godot Unit Testing) addon: optional GUT tests are expected to be placed in `project/tests/unit/`

## Recommended project structure

```
root/
├── .github/             # GitHub Actions workflows, issue templates, and PR rules
├── .hooks/              # Local Git hooks (pre-commit formatting, linting)
├── scripts/             # Build, export, and CI automation scripts, no godot scripts
└── project/             # Godot project root, project.godot sits here
    ├── addons/          # Godot default
    ├── assets/          # Assets made by us (under CC BY-NC-SA 4.0)
      ├── audio/
        ├── music/
        └── sfx/
      └── textures/
    ├── assets_external/ # Every 3rd party asset(pack) and their custom licenses
    ├── components/      # Scripts and scenes that are reusable across modules
    ├── data/            # Static game data from custom resources (.tres), no scripts
    ├── editor_scripts/  # For scripts that are run manually 
    ├── global/          
      ├── autoload/      # Autoload scenes and scripts
      └── static/        # Static classes
    ├── modules/         # Level, world, main menu, tutorial, etc
    ├── shaders/
    └── tests/           # Unit tests
  ```

- Directory and file names must be in snake case
- Scenes and their scripts go together, don't use root "scenes" and "scripts" folders
- Every asset produced by us that's not a godot file type (.tscn, .gd, .res, etc) goes into the `project/assets/` directory that has the  CC BY-NC-SA 4.0 license file at the root level
- Every other 3rd party assets goes into `project/assets_external`
- No extra files in project/ main directory that aren't required
