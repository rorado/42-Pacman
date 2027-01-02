from types import SimpleNamespace
from unittest.mock import Mock, call

import pytest

import src.graphics.renderer as renderer_module
from src.core.game_state import GameState
from src.graphics.renderer import Renderer


@pytest.fixture
def make_renderer(monkeypatch):
    mlx = Mock()
    images = SimpleNamespace(
        wall_image="wall",
        pacgum_image="pacgum",
        pacgum_width=6,
        pacgum_height=4,
        pacman_image="pacman",
        pacman_width=16,
        pacman_height=16,
        super_pacgum_image="super-pacgum",
        super_pacgum_width=12,
        super_pacgum_height=10,
        ghost_images={
            "red": ("red-ghost", (16, 16)),
            "pink": ("pink-ghost", (16, 16)),
            "light_blue": ("blue-ghost", (16, 16)),
            "yellow": ("yellow-ghost", (16, 16)),
        },
    )
    monkeypatch.setattr(
        renderer_module,
        "ImageAssets",
        lambda *_args, **_kwargs: images,
    )

    def create_renderer(
        window_width: int,
        window_height: int,
    ) -> Renderer:
        return Renderer(
            mlx,
            1,
            2,
            window_width,
            window_height,
        )

    return create_renderer


@pytest.mark.parametrize(
    ("window_width", "window_height", "maze_width", "maze_height", "expected"),
    [
        (400, 500, 20, 10, (16, 40, 198)),
        (800, 300, 10, 10, (19, 305, 83)),
        (1200, 800, 10, 10, (32, 440, 268)),
    ],
)
def test_calculate_maze_layout_sizes_and_centers_maze(
    make_renderer,
    window_width,
    window_height,
    maze_width,
    maze_height,
    expected,
):
    renderer = make_renderer(window_width, window_height)

    assert renderer._calculate_maze_layout(maze_width, maze_height) == expected


@pytest.mark.parametrize(
    ("window_width", "window_height", "maze_width", "maze_height"),
    [
        (350, 300, 20, 10),
        (800, 250, 10, 10),
    ],
)
def test_calculate_maze_layout_rejects_maze_that_wont_fit(
    make_renderer,
    window_width,
    window_height,
    maze_width,
    maze_height,
):
    renderer = make_renderer(window_width, window_height)

    with pytest.raises(ValueError, match="is too large"):
        renderer._calculate_maze_layout(maze_width, maze_height)


def test_draw_cell_walls_draws_each_requested_wall_in_the_right_direction(
    make_renderer,
):
    renderer = make_renderer(400, 300)
    renderer.cell_size = 3

    renderer.draw_cell_walls(15, 10, 20)

    assert renderer.mlx.mlx_put_image_to_window.call_args_list == [
        call(1, 2, "wall", 10, 20),
        call(1, 2, "wall", 11, 20),
        call(1, 2, "wall", 12, 20),
        call(1, 2, "wall", 13, 20),
        call(1, 2, "wall", 13, 21),
        call(1, 2, "wall", 13, 22),
        call(1, 2, "wall", 10, 23),
        call(1, 2, "wall", 11, 23),
        call(1, 2, "wall", 12, 23),
        call(1, 2, "wall", 10, 20),
        call(1, 2, "wall", 10, 21),
        call(1, 2, "wall", 10, 22),
    ]


def test_draw_maze_places_pacgums_at_cell_centers(make_renderer):
    renderer = make_renderer(200, 250)
    state = GameState(
        maze=[[0, 0], [0, 0]],
        pacgums={(0, 0), (0, 1)},
        super_pacgums={(0, 1), (1, 1)},
    )

    renderer.draw_maze(state)

    assert renderer.mlx.mlx_put_image_to_window.call_args_list == [
        call(1, 2, "pacgum", 81, 135),
        call(1, 2, "super-pacgum", 110, 132),
        call(1, 2, "super-pacgum", 110, 164),
        call(1, 2, "pacman", 108, 161),
    ]


def test_draw_maze_draws_ghosts_at_state_positions(make_renderer):
    renderer = make_renderer(500, 400)
    state = GameState(
        maze=[[0] * 8 for _ in range(6)],
        pacgums=set(),
        super_pacgums=set(),
        ghosts={
            "red": (1, 1),
            "pink": (1, 6),
            "light_blue": (4, 1),
            "yellow": (4, 6),
        },
    )

    renderer.draw_maze(state)

    assert renderer.mlx.mlx_put_image_to_window.call_args_list == [
        call(1, 2, "red-ghost", 162, 172),
        call(1, 2, "pink-ghost", 322, 172),
        call(1, 2, "blue-ghost", 162, 268),
        call(1, 2, "yellow-ghost", 322, 268),
        call(1, 2, "pacman", 258, 236),
    ]


def test_draw_clears_window_draws_title_and_renders_maze(make_renderer):
    renderer = make_renderer(1200, 800)
    state = object()
    renderer.draw_maze = Mock()

    renderer.draw(state)

    assert renderer.mlx.method_calls == [
        call.mlx_clear_window(1, 2),
        call.mlx_string_put(1, 2, 550, 40, 255, "PAC-MAN"),
    ]
    renderer.draw_maze.assert_called_once_with(state)
