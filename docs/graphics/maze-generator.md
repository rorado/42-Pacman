# MazeGenerator

`mazegenerator` generates seeded or random mazes and provides a shortest path
between its entry and exit.

## Package information

| Field | Value |
|---|---|
| Version | 2.1.0 |
| Summary | A simple maze generator class, `MazeGenerator` |
| Author | ol <ol@42.fr> |
| License | MIT |

This repository pins the package to the local wheel in `pyproject.toml`.
Install project dependencies with:

```bash
uv sync
```

To install the wheel separately in another environment:

```bash
python -m pip install mazegenerator-2.1.0-py3-none-any.whl
```

## Quick start

```python
from mazegenerator import MazeGenerator

generator = MazeGenerator(size=(20, 20), perfect=False, seed=42)

maze = generator.maze
path = generator.shortest_path

print(f"Grid size: {len(maze[0])}x{len(maze)}")
print(f"Entry: {generator.maze_entry}; exit: {generator.maze_exit}")
print(f"Shortest path: {path}")
```

The constructor accepts `size=(width, height)`, `perfect=False`,
`entry_cell=(0, 0)`, `exit_cell=(-1, -1)`, and `seed=0`. The default size is
`(15, 15)`. An out-of-bounds exit, including the default `(-1, -1)`, resolves
to the bottom-right cell. A positive seed reproduces the same maze; seed `0`
uses a random seed.

## Maze and wall encoding

`maze` is a row-major 2D list, accessed as `maze[y][x]`. Each cell is an
integer bit mask; a set bit means that wall exists:

Each cell stores wall information in the 4 low bits of an int:

| Wall | Direction | Bit | Decimal mask |
|---|---|---:|---:|
| North | Up ↑   | 0 | 1 |
| East | Right → | 1 | 2 |
| South | Down ↓ | 2 | 4 |
| West | Left ←  | 3 | 8 |

For example, test a cell's east wall with `cell & 2`. The entry and exit
properties are `(x, y)` coordinate tuples in the current package
implementation.

## Public API

- `MazeGenerator(...)`: create and generate a maze.
- `generate(seed=0)`: generate a new maze. A positive seed is reproducible;
  zero selects a random seed.
- `maze`: 2D list of integer wall masks.
- `maze_entry`, `maze_exit`: entry and exit coordinates.
- `shortest_path`: path encoded with `N`, `E`, `S`, and `W`; the package
  annotates this property as `str | bool`.

`perfect=True` produces a maze with a unique route between cells. An
imperfect maze may contain loops and multiple routes. The package also inserts
a `42` pattern into the maze.

## Release notes

- **2.1.0**: Pac-Man compatibility fix.
- **2.0.2**: shortest-path search changed to breadth-first search, and the
  package exports `MazeGenerator` from its top-level module.
- **1.0.0**: initial release.
