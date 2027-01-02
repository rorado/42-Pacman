from src.core.game_state import GameState


def test_from_maze_places_ghosts_at_inner_corners():
    state = GameState.from_maze([[0] * 8 for _ in range(6)])

    assert state.player_position == (3, 4)
    assert state.ghosts == {
        "red": (1, 1),
        "pink": (1, 6),
        "light_blue": (4, 1),
        "yellow": (4, 6),
    }
