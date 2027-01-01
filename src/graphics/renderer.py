""" A simple 2D graphics renderer. """

# pyright: reportMissingImports=false
# pylint: disable=import-error

from mlx import Mlx

from ..core.game_state import GameState
from .resources import ImageAssets


MAX_cell_SIZE = 32
MIN_cell_SIZE = 16
SIDE_MARGIN = 32
HEADER_HEIGHT = 80
FOOTER_HEIGHT = 24

NORTH_WALL = 1
EAST_WALL = 2
SOUTH_WALL = 4
WEST_WALL = 8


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
        """Initialize the renderer with a graphics context and window."""
        self.mlx = mlx
        self.mlx_ptr = mlx_ptr
        self.window_ptr = window_ptr
        self.window_width = window_width
        self.window_height = window_height
        self.cell_size = 0
        self.images = ImageAssets(self.mlx, self.mlx_ptr)

    def draw_wall(
        self,
        x1: int,
        y1: int,
        x2: int,
        y2: int,
    ) -> None:
        """Draw a wall segment between two points.
        
        Arguments:
            x1, y1: Coordinates of the first point.
            x2, y2: Coordinates of the second point.
        """
        if y1 == y2:  # Horizontal wall
            for x in range(x1, x2):
                self.mlx.mlx_put_image_to_window(
                    self.mlx_ptr, self.window_ptr, self.images.wall_image,
                    x, y1,
                )

        elif x1 == x2:  # Vertical wall
            for y in range(y1, y2):
                self.mlx.mlx_put_image_to_window(
                    self.mlx_ptr, self.window_ptr, self.images.wall_image,
                    x1, y,
                )

    def draw_cell_walls(self, cell: int, x: int, y: int) -> None:
        """Draw the walls that exist around one maze cell.
        
        Arguments:
            cell: The cell value indicating which walls are present.
            x, y: The top-left corner of the cell in pixels.
        """
        cell_right = x + self.cell_size
        cell_bottom = y + self.cell_size

        if cell & NORTH_WALL:
            self.draw_wall(x, y, cell_right, y)

        if cell & EAST_WALL:
            self.draw_wall(cell_right, y, cell_right, cell_bottom)

        if cell & SOUTH_WALL:
            self.draw_wall(x, cell_bottom, cell_right, cell_bottom)

        if cell & WEST_WALL:
            self.draw_wall(x, y, x, cell_bottom)

    def draw_pacgum(self, center_x: int, center_y: int) -> None:
        """Draw the Pacgum image centered in a maze cell.
        
        Arguments:
            center_x, center_y: The pixel coordinates of the cell's center.
        """
        x = center_x - self.images.pacgum_width // 2
        y = center_y - self.images.pacgum_height // 2
        self.mlx.mlx_put_image_to_window(
            self.mlx_ptr,
            self.window_ptr,
            self.images.pacgum_image,
            x,
            y,
        )

    def draw_super_pacgum(self, center_x: int, center_y: int) -> None:
        """Draw a super-Pacgum centered in a maze cell.
        
        Arguments:
            center_x, center_y: The pixel coordinates of the cell's center.
        """
        x = center_x - self.images.super_pacgum_width // 2
        y = center_y - self.images.super_pacgum_height // 2
        self.mlx.mlx_put_image_to_window(
            self.mlx_ptr,
            self.window_ptr,
            self.images.super_pacgum_image,
            x,
            y,
        )

    def _calculate_maze_layout(
        self, maze_width: int, maze_height: int
    ) -> tuple[int, int, int]:
        """Return the cell size and centered maze offsets.
        
        Arguments:
            maze_width: The number of cells horizontally.
            maze_height: The number of cells vertically.
        Returns:
            A tuple of (cell_size, offset_x, offset_y) 
             - cell_size: is the size of each cell in pixels
             - offset_x, offset_y: are the pixel offsets to center the maze in the win
        """
        available_width = self.window_width - 2 * SIDE_MARGIN
        available_height = self.window_height - HEADER_HEIGHT - FOOTER_HEIGHT
        cell_size = min(
            MAX_cell_SIZE,
            available_width // maze_width,
            available_height // maze_height,
        )
        if cell_size < MIN_cell_SIZE:
            raise ValueError(
                f"Maze {maze_width}x{maze_height} is too large for "
                f"a {self.window_width}x{self.window_height} window"
            )

        maze_pixel_width = maze_width * cell_size
        maze_pixel_height = maze_height * cell_size
        offset_x = SIDE_MARGIN + (available_width - maze_pixel_width) // 2
        offset_y = HEADER_HEIGHT + (available_height - maze_pixel_height) // 2
        return cell_size, offset_x, offset_y

    def _draw_ghosts(
        self,
        state: GameState,
        offset_x: int,
        offset_y: int,
    ) -> None:
        """Draw each ghost at its position from the game state."""
        for name, (ghost_row, ghost_column) in state.ghosts.items():
            center_x = (
                offset_x + ghost_column * self.cell_size + self.cell_size // 2
            )
            center_y = (
                offset_y + ghost_row * self.cell_size + self.cell_size // 2
            )
            image, (width, height) = self.images.ghost_images[name]
            self.mlx.mlx_put_image_to_window(
                self.mlx_ptr,
                self.window_ptr,
                image,
                center_x - width // 2,
                center_y - height // 2,
            )

    def draw_maze(self, state: GameState) -> None:
        """Draw the maze centered in the game window.
        
        Arguments:
            state: The current game state containing the maze and Pacgum positions.
        """
        maze = state.maze
        maze_width, maze_height = len(maze[0]), len(maze)

        self.cell_size, offset_x, offset_y = self._calculate_maze_layout(
            maze_width, maze_height
        )

        for row_index, row in enumerate(maze):
            for column_index, cell in enumerate(row):
                x = offset_x + column_index * self.cell_size
                y = offset_y + row_index * self.cell_size
                self.draw_cell_walls(cell, x, y)

                position = (row_index, column_index)
                center_x = x + self.cell_size // 2
                center_y = y + self.cell_size // 2
                if position in state.super_pacgums:
                    self.draw_super_pacgum(center_x, center_y)
                elif position in state.pacgums:
                    self.draw_pacgum(center_x, center_y)

        self._draw_ghosts(state, offset_x, offset_y)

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
        """Draw a complete frame immediately.
        
        Arguments:
            state: The current game state containing the maze and Pacgum positions.
        """
        self.mlx.mlx_clear_window(self.mlx_ptr, self.window_ptr)
        self._draw_title()
        self.draw_maze(state)

    def close(self) -> None:
        """Release renderer resources."""
        self.images.close()
