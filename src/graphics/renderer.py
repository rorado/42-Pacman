""" A simple 2D graphics renderer. """

# pyright: reportMissingImports=false
# pylint: disable=import-error

from mlx import Mlx

from src.core.game_state import GameState
from src.graphics.resources import ImageAssets
from src.graphics.maze_renderer import HEADER_HEIGHT, MazeRenderer


class Renderer(MazeRenderer):
    """Draw complete game frames, delegating maze contents to MazeRenderer."""

    def __init__(
        self,
        mlx: Mlx,
        mlx_ptr: int,
        window_ptr: int,
        window_width: int,
        window_height: int,
    ) -> None:
        """Initialize the renderer with a graphics context and window."""
        images = ImageAssets(mlx, mlx_ptr)
        super().__init__(
            mlx,
            mlx_ptr,
            window_ptr,
            window_width,
            window_height,
            images,
        )

    def draw_title(self) -> None:
        """Draw the game title at the top of the window."""
        title = "PAC-MAN"
        self.mlx.mlx_string_put(
            self.mlx_ptr,
            self.window_ptr,
            self.window_width // 2 - 50,
            HEADER_HEIGHT // 2,
            255,
            title,
        )

    def draw(self, state: GameState) -> None:
        """Draw a complete frame immediately.

        Arguments:
            state: The current game state containing the maze and Pacgum
                positions.
        """
        self.mlx.mlx_clear_window(self.mlx_ptr, self.window_ptr)
        self.draw_title()
        self.draw_maze(state)

    def close(self) -> None:
        """Release renderer resources."""
        self.images.close()
