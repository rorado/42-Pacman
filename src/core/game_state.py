"""Minimal maze and pellet state shared with the renderer."""

from typing import Literal


MazePosition = tuple[int, int]
PacgumKind = Literal["pacgum", "super_pacgum"]
GhostName = Literal["red", "pink", "light_blue", "yellow"]


class GameState:
    """Maze and Pacgums that are still present in the current level."""

    def __init__(
        self,
        maze: list[list[int]],
        pacgums: set[MazePosition],
        super_pacgums: set[MazePosition],
        ghosts: dict[GhostName, MazePosition] | None = None,
        player_position: MazePosition | None = None,
    ) -> None:
        self.maze = maze
        self.pacgums = pacgums
        self.super_pacgums = super_pacgums
        self.ghosts = ghosts if ghosts is not None else {}
        self.player_position = player_position or (
            len(maze) // 2,
            len(maze[0]) // 2,
        )

    def consume_pacgum(self, position: MazePosition) -> PacgumKind | None:
        """Remove a remaining Pacgum and return its kind, if present."""
        if position in self.super_pacgums:
            self.super_pacgums.remove(position)
            return "super_pacgum"
        if position in self.pacgums:
            self.pacgums.remove(position)
            return "pacgum"
        return None

    @classmethod
    def from_maze(cls, maze: list[list[int]]) -> "GameState":
        """Place a Pacgum in each traversable cell except the start cell."""
        if not maze or not maze[0]:
            raise ValueError("Maze must contain at least one cell")

        height = len(maze)
        width = len(maze[0])
        for row in maze:
            if len(row) != width:
                raise ValueError("Maze rows must all have the same width")

        player_start = (height // 2, width // 2)
        corner_positions = {
            (1, 1),
            (1, width - 2),
            (height - 2, 1),
            (height - 2, width - 2),
        }
        super_pacgums = {
            position
            for position in corner_positions
            if position != player_start
            and maze[position[0]][position[1]] != 15
        }
        ghosts: dict[GhostName, MazePosition] = {
            "red": (1, 1),
            "pink": (1, width - 2),
            "light_blue": (height - 2, 1),
            "yellow": (height - 2, width - 2),
        }

        pacgums: set[MazePosition] = set()
        for row_index, row in enumerate(maze):
            for column_index, cell in enumerate(row):
                position = (row_index, column_index)
                if (
                    cell != 15
                    and position != player_start
                    and position not in super_pacgums
                ):
                    pacgums.add(position)

        return cls(maze, pacgums, super_pacgums, ghosts)
