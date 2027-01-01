""" Main entry point for the graphics module. """


from mazegenerator import MazeGenerator

from ..core.parce import Config, parse
from ..core.game_state import GameState
from .window import GameWindow
from .renderer import Renderer


def main() -> None:
    """ Main function to run the graphics module """
    config = Config.model_validate(parse("config.json"))
    first_level = config.levels[-1]
    maze = MazeGenerator(
        size=(first_level.width, first_level.height),
        perfect=False,
        seed=config.seed,
    ).maze
    game_state = GameState.from_maze(maze)

    window = GameWindow(1200, 800, "PAC-MAN")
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
