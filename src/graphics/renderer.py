""" A simple 2D graphics renderer. """

# pyright: reportMissingImports=false
# pylint: disable=import-error
from mlx import Mlx
from mazegenerator import MazeGenerator


TILE_SIZE = 32
TILE_SIZE = 32
WALL_COLOR = 0xFF0000FF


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
                self.mlx.mlx_pixel_put(self.mlx_ptr, self.window_ptr, x, y1, WALL_COLOR)

        elif x1 == x2:  # Vertical wall
            for y in range(y1, y2):
                self.mlx.mlx_pixel_put(self.mlx_ptr, self.window_ptr, x1, y, WALL_COLOR)

    

    def draw_maze(self, maze):
        offset_x = 320
        offset_y = 80

        for row in range(len(maze)):
            for col in range(len(maze[row])):
                cell = maze[row][col]

                x = offset_x + col * TILE_SIZE
                y = offset_y + row * TILE_SIZE

                # North
                if cell & 1:
                    self.draw_wall(
                        x, y, x + TILE_SIZE, y
                    )

                # East
                if cell & 2:
                    self.draw_wall(
                        x + TILE_SIZE, y,
                        x + TILE_SIZE, y + TILE_SIZE
                    )

                # South
                if cell & 4:
                    self.draw_wall(
                        x, y + TILE_SIZE,
                        x + TILE_SIZE, y + TILE_SIZE
                    )

                # West
                if cell & 8:
                    self.draw_wall(
                        x, y,
                        x, y + TILE_SIZE
                    )

    def draw(self) -> None:
        """ Draw the current frame """
        self.mlx.mlx_string_put(
            self.mlx_ptr,
            self.window_ptr,
            450,
            350,
            255,
            "PAC-MAN",
        )
        self.draw_maze(self.maze)

