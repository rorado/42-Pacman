"""Maze-specific drawing operations for the graphics renderer."""

# pyright: reportMissingImports=false
# pylint: disable=import-error

from mlx import Mlx

from src.core.game_state import GameState
from src.graphics.resources import ImageAssets

MAX_CELL_SIZE = 32
MIN_CELL_SIZE = 16
SIDE_MARGIN = 32
HEADER_HEIGHT = 80
FOOTER_HEIGHT = 24

NORTH_WALL = 1
EAST_WALL = 2
SOUTH_WALL = 4
WEST_WALL = 8


class MazeRenderer:
    """Draw maze walls, items, and ghosts within a game window."""

    def __init__(
        self,
        mlx: Mlx,
        mlx_ptr: int,
        window_ptr: int,
        window_width: int,
        window_height: int,
        images: ImageAssets,
    ) -> None:
        self.mlx = mlx
        self.mlx_ptr = mlx_ptr
        self.window_ptr = window_ptr
        self.window_width = window_width
        self.window_height = window_height
        self.cell_size = 0
        self.images = images

    def draw_wall(
        self,
        x1: int,
        y1: int,
        x2: int,
        y2: int,
    ) -> None:
        """Draw a wall segment between two points."""
        if y1 == y2:
            for wall_x in range(x1, x2):
                self.mlx.mlx_put_image_to_window(
                    self.mlx_ptr, self.window_ptr, self.images.wall_image,
                    wall_x, y1,
                )
        elif x1 == x2:
            for wall_y in range(y1, y2):
                self.mlx.mlx_put_image_to_window(
                    self.mlx_ptr, self.window_ptr, self.images.wall_image,
                    x1, wall_y,
                )

    def draw_cell_walls(
        self, cell: int, cell_x: int, cell_y: int
    ) -> None:
        """Draw the walls present around one maze cell."""
        cell_right = cell_x + self.cell_size
        cell_bottom = cell_y + self.cell_size

        if cell & NORTH_WALL:
            self.draw_wall(cell_x, cell_y, cell_right, cell_y)
        if cell & EAST_WALL:
            self.draw_wall(cell_right, cell_y, cell_right, cell_bottom)
        if cell & SOUTH_WALL:
            self.draw_wall(cell_x, cell_bottom, cell_right, cell_bottom)
        if cell & WEST_WALL:
            self.draw_wall(cell_x, cell_y, cell_x, cell_bottom)

    def draw_pacgum(self, center_x: int, center_y: int) -> None:
        """Draw a Pacgum centered in a maze cell."""
        draw_x = center_x - self.images.pacgum_width // 2
        draw_y = center_y - self.images.pacgum_height // 2
        self.mlx.mlx_put_image_to_window(
            self.mlx_ptr,
            self.window_ptr,
            self.images.pacgum_image,
            draw_x,
            draw_y,
        )

    def draw_super_pacgum(self, center_x: int, center_y: int) -> None:
        """Draw a super-Pacgum centered in a maze cell."""
        draw_x = center_x - self.images.super_pacgum_width // 2
        draw_y = center_y - self.images.super_pacgum_height // 2
        self.mlx.mlx_put_image_to_window(
            self.mlx_ptr,
            self.window_ptr,
            self.images.super_pacgum_image,
            draw_x,
            draw_y,
        )

    def draw_maze(self, state: GameState) -> None:
        """Draw the maze centered in the game window."""
        maze = state.maze
        maze_width, maze_height = len(maze[0]), len(maze)

        self.cell_size, offset_x, offset_y = self._calculate_maze_layout(
            maze_width, maze_height
        )

        for row_index, row in enumerate(maze):
            for column_index, cell in enumerate(row):
                cell_x = offset_x + column_index * self.cell_size
                cell_y = offset_y + row_index * self.cell_size
                self.draw_cell_walls(cell, cell_x, cell_y)

                position = (row_index, column_index)
                center_x = cell_x + self.cell_size // 2
                center_y = cell_y + self.cell_size // 2
                if position in state.super_pacgums:
                    self.draw_super_pacgum(center_x, center_y)
                elif position in state.pacgums:
                    self.draw_pacgum(center_x, center_y)

        self._draw_ghosts(state, offset_x, offset_y)
        self._draw_pacman(state, offset_x, offset_y)

    def _calculate_maze_layout(
        self, maze_width: int, maze_height: int
    ) -> tuple[int, int, int]:
        """Return the cell size and centered maze offsets."""
        available_width = self.window_width - 2 * SIDE_MARGIN
        available_height = self.window_height - HEADER_HEIGHT - FOOTER_HEIGHT
        cell_size = min(
            MAX_CELL_SIZE,
            available_width // maze_width,
            available_height // maze_height,
        )
        if cell_size < MIN_CELL_SIZE:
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

    def _draw_pacman(
        self,
        state: GameState,
        offset_x: int,
        offset_y: int,
    ) -> None:
        """Draw Pac-Man at the cell position supplied by the game state."""
        player_row, player_column = state.player_position
        center_x = (
            offset_x + player_column * self.cell_size + self.cell_size // 2
        )
        center_y = (
            offset_y + player_row * self.cell_size + self.cell_size // 2
        )
        self.mlx.mlx_put_image_to_window(
            self.mlx_ptr,
            self.window_ptr,
            self.images.pacman_image,
            center_x - self.images.pacman_width // 2,
            center_y - self.images.pacman_height // 2,
        )
