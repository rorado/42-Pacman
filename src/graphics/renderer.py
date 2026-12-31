""" A simple 2D graphics renderer. """

# pyright: reportMissingImports=false
# pylint: disable=import-error

from mlx import Mlx

from ..core.game_state import GameState


MAX_TILE_SIZE = 32
MIN_TILE_SIZE = 16
WALL_COLOR = 0xFF0000FF
SIDE_MARGIN = 32
HEADER_HEIGHT = 80
FOOTER_HEIGHT = 24

NORTH_WALL = 1
EAST_WALL = 2
SOUTH_WALL = 4
WEST_WALL = 8

PACGUM_PATH = "assets/pacgum.png"


class Renderer:
    """ renderer class for drawing shapes and images on the screen """
    def __init__(
        self,
        mlx: Mlx,
        mlx_ptr: int,
        window_ptr: int,
        window_width: int,
        window_height: int,
    ) -> None:
        self.mlx = mlx
        self.mlx_ptr = mlx_ptr
        self.window_ptr = window_ptr
        self.window_width = window_width
        self.window_height = window_height

        pacgum_image, self.pacgum_width, self.pacgum_height = (
            self.mlx.mlx_png_file_to_image(self.mlx_ptr, PACGUM_PATH)
        )
        if pacgum_image is None:
            raise RuntimeError(f"Could not load Pacgum image: {PACGUM_PATH}")
        self.pacgum_image = pacgum_image

    def close(self) -> None:
        """Release the Pacgum image."""
        self.mlx.mlx_destroy_image(self.mlx_ptr, self.pacgum_image)

    def draw_wall(
        self,
        x1: int,
        y1: int,
        x2: int,
        y2: int,
    ) -> None:
        """Draw one horizontal or vertical wall."""

        if y1 == y2:  # Horizontal wall
            for x in range(x1, x2):
                self.mlx.mlx_pixel_put(
                    self.mlx_ptr, self.window_ptr, x, y1, WALL_COLOR
                )

        elif x1 == x2:  # Vertical wall
            for y in range(y1, y2):
                self.mlx.mlx_pixel_put(
                    self.mlx_ptr, self.window_ptr, x1, y, WALL_COLOR
                )

    def draw_cell_walls(self, cell, x, y):
        """Draw the walls that exist around one maze cell."""
        tile_right = x + self.tile_size
        tile_bottom = y + self.tile_size

        if cell & NORTH_WALL:
            self.draw_wall(x, y, tile_right, y)

        if cell & EAST_WALL:
            self.draw_wall(tile_right, y, tile_right, tile_bottom)

        if cell & SOUTH_WALL:
            self.draw_wall(x, tile_bottom, tile_right, tile_bottom)

        if cell & WEST_WALL:
            self.draw_wall(x, y, x, tile_bottom)

    def draw_pacgum(self, center_x: int, center_y: int) -> None:
        """Draw the Pacgum image centered in a maze cell."""
        x = center_x - self.pacgum_width // 2
        y = center_y - self.pacgum_height // 2
        self.mlx.mlx_put_image_to_window(
            self.mlx_ptr,
            self.window_ptr,
            self.pacgum_image,
            x,
            y,
        )

    def draw_maze(self, state: GameState) -> None:
        """Draw the maze centered in the game window."""
        maze = state.maze
        maze_width, maze_height = len(maze[0]), len(maze)

        available_width = self.window_width - 2 * SIDE_MARGIN
        available_height = self.window_height - HEADER_HEIGHT - FOOTER_HEIGHT
        self.tile_size = min(
            MAX_TILE_SIZE,
            available_width // maze_width,
            available_height // maze_height,
        )
        if self.tile_size < MIN_TILE_SIZE:
            raise ValueError(
                f"Maze {maze_width}x{maze_height} is too large for "
                f"a {self.window_width}x{self.window_height} window"
            )

        maze_pixel_width = maze_width * self.tile_size
        maze_pixel_height = maze_height * self.tile_size
        offset_x = SIDE_MARGIN + (available_width - maze_pixel_width) // 2
        offset_y = HEADER_HEIGHT + (available_height - maze_pixel_height) // 2

        for row_index, row in enumerate(maze):
            for column_index, cell in enumerate(row):
                x = offset_x + column_index * self.tile_size
                y = offset_y + row_index * self.tile_size
                self.draw_cell_walls(cell, x, y)

                if (row_index, column_index) in state.pacgums:
                    center_x = x + self.tile_size // 2
                    center_y = y + self.tile_size // 2
                    self.draw_pacgum(center_x, center_y)

    def _draw_title(self) -> None:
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
        """Draw a complete frame immediately."""
        self.mlx.mlx_clear_window(self.mlx_ptr, self.window_ptr)
        self._draw_title()
        self.draw_maze(state)
