"""Minimal maze and pellet state shared with the renderer."""


MazePosition = tuple[int, int]


class GameState:
    """Maze and Pacgums that are still present in the current level."""

    def __init__(
        self, maze: list[list[int]], pacgums: set[MazePosition]
    ) -> None:
        self.maze = maze
        self.pacgums = pacgums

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
        pacgums: set[MazePosition] = set()
        for row_index, row in enumerate(maze):
            for column_index, cell in enumerate(row):
                position = (row_index, column_index)
                if cell != 15 and position != player_start:
                    pacgums.add(position)

        return cls(maze, pacgums)
