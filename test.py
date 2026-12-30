from mazegenerator import MazeGenerator

generator = MazeGenerator(
    size=(20, 20),
    perfect=False,
    seed=42,
)

maze_grid = generator.maze

print(len(maze_grid))
for row in maze_grid:
    print(row)