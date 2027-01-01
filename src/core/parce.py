import json
from typing import Any
from pydantic import BaseModel, Field

DEFAULT_CONFIG: dict[str, Any] = {
    "lives": 3,
    "pacgum": 42,
    "seed": 42,
    "levels": [{"width": 20, "height": 20}],
    "level_max_time": 90,
    "points_per_pacgum": 10,
    "points_per_super_pacgum": 50,
    "points_per_ghost": 200,
    "highscore_filename": "highscores.json",
}


class LevelConfig(BaseModel):
    """Dimensions for one configured maze level."""

    width: int = Field(gt=0)
    height: int = Field(gt=0)


class Config(BaseModel):
    lives: int = Field(default=DEFAULT_CONFIG["lives"], gt=0)
    pacgum: int = Field(default=DEFAULT_CONFIG["pacgum"], gt=0)
    seed: int = Field(default=DEFAULT_CONFIG["seed"], gt=0)
    levels: list[LevelConfig] = Field(
        default_factory=lambda: [LevelConfig(width=20, height=20)],
        min_length=1,
    )
    level_max_time: int = Field(default=DEFAULT_CONFIG["level_max_time"], gt=0)
    points_per_pacgum: int = Field(
        default=DEFAULT_CONFIG["points_per_pacgum"], ge=0
    )
    points_per_super_pacgum: int = Field(
        default=DEFAULT_CONFIG["points_per_super_pacgum"], ge=0
    )
    points_per_ghost: int = Field(
        default=DEFAULT_CONFIG["points_per_ghost"], ge=0
    )
    highscore_filename: str = "highscores.json"


def parse(config_path: str = "config.json") -> dict[str, Any]:
    """Read and parse the configuration file."""
    content = ""

    try:
        with open(config_path, "r", encoding="utf-8") as file:
            for line in file:
                in_string = False
                escaped = False
                index = 0

                while index < len(line):
                    character = line[index]
                    if escaped:
                        escaped = False
                    elif character == "\\" and in_string:
                        escaped = True
                    elif character == '"':
                        in_string = not in_string
                    elif not in_string and (
                        character == "#" or line[index:index + 2] == "//"
                    ):
                        line = line[:index]
                        break
                    index += 1

                content += line

        config = json.loads(content)
    except OSError as error:
        print(f"File error: {error}")
        return DEFAULT_CONFIG.copy()
    except json.JSONDecodeError as error:
        print(f"Line: {error.lineno}")
        print(f"Column: {error.colno}")
        print(f"Position: {error.pos}")
        print(f"Message: {error.msg}")
        return DEFAULT_CONFIG.copy()

    if not isinstance(config, dict):
        print("Configuration must be a dictionary")
        return DEFAULT_CONFIG.copy()

    return config
