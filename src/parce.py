
import json
from copy import deepcopy
from typing import Any

from pydantic import (
    BaseModel,
    Field,
    field_validator,
    ValidationError,
    ValidationInfo,
    ValidatorFunctionWrapHandler,
)


DEFAULT_CONFIG = {
    "lives": 5,
    "pacgum": 42,
    "seed": 42,
    "level": [{"width": 50, "height": 20}],
    "level_max_time": 90,
    "points_per_pacgum": 10,
    "points_per_super_pacgum": 50,
    "points_per_ghost": 200,
    "highscore_filename": "highscores.json",
}


class LevelConfig(BaseModel):
    """Dimensions for one configured maze level."""

    width: int = Field(
        default=DEFAULT_CONFIG["level"][0]["width"],
        gt=0,
        strict=True,
    )

    height: int = Field(
        default=DEFAULT_CONFIG["level"][0]["height"],
        gt=0,
        strict=True,
    )

    @field_validator("*", mode="wrap")
    def validate_dimensions(
        value: Any,
        handler: ValidatorFunctionWrapHandler,
        info: ValidationInfo,
    ) -> Any:
        try:
            return handler(value)

        except ValidationError:
            default = DEFAULT_CONFIG["level"][0][info.field_name]

            print(f"Invalid {info.field_name}: {value}")
            print(f"Using default value: {default}")

            return handler(default)


class Config(BaseModel):
    """Game configuration model."""

    lives: int = Field(
        default=DEFAULT_CONFIG["lives"], gt=0, strict=True
    )

    pacgum: int = Field(
        default=DEFAULT_CONFIG["pacgum"], gt=0, strict=True
    )

    seed: int = Field(
        default=DEFAULT_CONFIG["seed"], gt=0, strict=True
    )

    level: list[LevelConfig] = Field(
        default_factory=lambda: [
            LevelConfig(width = DEFAULT_CONFIG["level"][0]["width"], height = DEFAULT_CONFIG["level"][0]["height"])
        ],
        min_length=1,
    )

    level_max_time: int = Field(
        default=DEFAULT_CONFIG["level_max_time"],
        gt=0,
        strict=True,
    )

    points_per_pacgum: int = Field(
        default=DEFAULT_CONFIG["points_per_pacgum"],
        ge=0,
        strict=True,
    )

    points_per_super_pacgum: int = Field(
        default=DEFAULT_CONFIG["points_per_super_pacgum"],
        ge=0,
        strict=True,
    )

    points_per_ghost: int = Field(
        default=DEFAULT_CONFIG["points_per_ghost"],
        ge=0,
        strict=True,
    )

    highscore_filename: str = Field(
        default=DEFAULT_CONFIG["highscore_filename"],
        min_length=1,
        strict=True,
    )

    @field_validator("*", mode="wrap")
    def validate_fields(
        value: Any,
        handler: ValidatorFunctionWrapHandler,
        info: ValidationInfo,
    ) -> Any:
        try:
            return handler(value)
        except ValidationError:
            default = deepcopy(DEFAULT_CONFIG[info.field_name])

            print(f"Validation failed for {info.field_name}: {value}")
            print(f"Using default value: {default}")

            return handler(default)

def parse(config_path: str = "config.json") -> dict[str, Any]:
    """Read and parse the configuration file."""

    content = ""
    comments = ("#", "//")

    try:
        with open(config_path, "r", encoding="utf-8") as file:
            for line in file:
                if line.lstrip().startswith(comments):
                    content += "\n"
                    continue

                content += line

        config = json.loads(content)

    except (OSError, UnicodeError) as error:
        print(f"File error: {error}")
        return deepcopy(DEFAULT_CONFIG)

    except json.JSONDecodeError as error:
        print(f"Line: {error.lineno}")
        print(f"Column: {error.colno}")
        print(f"Position: {error.pos}")
        print(f"Message: {error.msg}")

        return deepcopy(DEFAULT_CONFIG)

    if not isinstance(config, dict):
        print("Configuration must be a dictionary")
        return deepcopy(DEFAULT_CONFIG)

    return config
