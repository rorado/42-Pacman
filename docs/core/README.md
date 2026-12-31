# Core

The core package currently loads a JSON configuration, validates supported
settings with Pydantic, and prints the configured number of lives.

## Run

From the repository root:

```bash
uv run python src/core/pac-man.py config.json
```

The `make run` target runs this command.

## Configuration

The `Config` model in `src/core/validator.py` defines these settings:

| Setting | Default | Validation |
|---|---:|---|
| `lives` | `3` | Greater than 0 |
| `pacgum` | `42` | Greater than 0 |
| `seed` | `42` | Greater than 0 |
| `level_max_time` | `90` | Greater than 0 |
| `points_per_pacgum` | `10` | 0 or greater |
| `points_per_super_pacgum` | `50` | 0 or greater |
| `points_per_ghost` | `200` | 0 or greater |
| `highscore_filename` | `"highscores.json"` | String |

`src/core/parce.py` reads the file and removes full-line comments beginning
with `#` or `//`. Inline comments are not supported; keep comments on their
own lines so the remaining content is valid JSON. If the file cannot be read
or parsed, the parser prints an error and returns its default configuration.

The current `Config` model does not define a `level` setting. Pydantic ignores
unknown fields by default, so such fields are not available through the
validated `Config` object.
