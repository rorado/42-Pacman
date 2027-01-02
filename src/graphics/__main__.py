""" Main entry point for the graphics module. """


from mazegenerator import MazeGenerator

from src.core.parce import Config, parse as parse_config
from src.core.game_state import GameState
from src.graphics.window import GameWindow
from src.graphics.renderer import Renderer


WINDOW_WIDTH = 1200
WINDOW_HEIGHT = 800
WINDOW_TITLE = "PAC-MAN"


def main() -> None:
    """ Main function to run the graphics module """
    config = Config.model_validate(parse_config("config.json"))
    first_level = config.levels[-1]
    maze = MazeGenerator(
        size=(first_level.width, first_level.height),
        perfect=False,
        seed=config.seed,
    ).maze
    game_state = GameState.from_maze(maze)

    window = GameWindow(WINDOW_WIDTH, WINDOW_HEIGHT, WINDOW_TITLE)
    renderer = None

    try:
        renderer = Renderer(
            window.mlx,
            window.mlx_ptr,
            window.window_ptr,
            window.width,
            window.height,
        )
        renderer.draw(game_state)
        window.run()

    except RuntimeError as exc:
        print(f"runtime error: {exc}")
    except ValueError as exc:
        print(f"value error: {exc}")
    finally:
        if renderer is not None:
            renderer.close()
        window.close()


if __name__ == "__main__":
    main()
