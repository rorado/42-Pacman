""" A simple 2D graphics renderer. """

# pyright: reportMissingImports=false
# pylint: disable=import-error
from mlx import Mlx
from mazegenerator import MazeGenerator


TILE_SIZE = 32
TILE_SIZE = 32
WALL_COLOR = 0xFF0000FF

NORTH_WALL = 1
EAST_WALL = 2
SOUTH_WALL = 4
WEST_WALL = 8


class Renderer:
    """ renderer class for drawing shapes and images on the screen """
    def __init__(self, mlx: Mlx, mlx_ptr: int, window_ptr: int) -> None:
        self.mlx = mlx
        self.mlx_ptr = mlx_ptr
        self.window_ptr = window_ptr
        mazegenerator = MazeGenerator(size=(20, 20), perfect=False, seed=42)
        self.maze = mazegenerator.maze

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
        tile_right = x + TILE_SIZE
        tile_bottom = y + TILE_SIZE

        if cell & NORTH_WALL:
            self.draw_wall(x, y, tile_right, y)

        if cell & EAST_WALL:
            self.draw_wall(tile_right, y, tile_right, tile_bottom)

        if cell & SOUTH_WALL:
            self.draw_wall(x, tile_bottom, tile_right, tile_bottom)

        if cell & WEST_WALL:
            self.draw_wall(x, y, x, tile_bottom)

    def draw_maze(self, maze):
        """Draw every cell in the maze, starting at its screen offset."""
        offset_x = 320
        offset_y = 80

        for row_index, row in enumerate(maze):
            for column_index, cell in enumerate(row):
                x = offset_x + column_index * TILE_SIZE
                y = offset_y + row_index * TILE_SIZE
                self.draw_cell_walls(cell, x, y)

    def _draw_title(self) -> None:
        self.mlx.mlx_string_put(
            self.mlx_ptr,
            self.window_ptr,
            590,
            50,
            255,
            "PAC-MAN",
        )

    def draw(self) -> None:
        """Draw a complete frame immediately."""
        self._draw_title()
        self.draw_maze(self.maze)

    # for debugging purposes
    # def draw_debug(self) -> None:
    #     """Temporarily draw the maze one cell at a time for debugging."""
    #     import time

    #     self._draw_title()
    #     row_index = 0
    #     column_index = 0
    #     last_cell_drawn = 0.0
    #     draw_interval_seconds = 0.05

    #     def draw_next_cell(_param: object) -> None:
    #         nonlocal row_index, column_index, last_cell_drawn

    #         now = time.monotonic()
    #         if now - last_cell_drawn < draw_interval_seconds:
    #             return

    #         if row_index >= len(self.maze):
    #             return

    #         row = self.maze[row_index]
    #         x = 320 + column_index * TILE_SIZE
    #         y = 80 + row_index * TILE_SIZE
    #         self.draw_cell_walls(row[column_index], x, y)
    #         last_cell_drawn = now

    #         column_index += 1
    #         if column_index == len(row):
    #             column_index = 0
    #             row_index += 1

    #     if self.mlx.mlx_loop_hook(
    #         self.mlx_ptr, draw_next_cell, None
    #     ) != 0:
    #         raise RuntimeError("Maze drawing hook registration failed")
