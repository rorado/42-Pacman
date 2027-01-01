from unittest.mock import Mock

import pytest

import src.graphics.window as window_module
from src.graphics.window import GameWindow


@pytest.fixture
def make_window(monkeypatch):
    mlx = Mock()
    mlx.mlx_init.return_value = 1
    mlx.mlx_new_window.return_value = 2
    mlx.mlx_key_hook.return_value = 0
    mlx.mlx_hook.return_value = 0
    monkeypatch.setattr(window_module, "Mlx", lambda: mlx)

    def create_window() -> GameWindow:
        return GameWindow(800, 600, "PAC-MAN")

    return create_window, mlx


def test_run_callbacks_exit_on_escape_and_window_close(make_window):
    create_window, mlx = make_window
    window = create_window()

    window.run()

    key_callback = mlx.mlx_key_hook.call_args.args[1]
    key_callback(65, None)
    mlx.mlx_loop_exit.assert_not_called()
    key_callback(65307, None)
    mlx.mlx_loop_exit.assert_called_once_with(1)

    mlx.mlx_loop_exit.reset_mock()
    close_callback = mlx.mlx_hook.call_args.args[3]
    close_callback(None)
    mlx.mlx_loop_exit.assert_called_once_with(1)
    mlx.mlx_loop.assert_called_once_with(1)


@pytest.mark.parametrize(
    ("keyboard_result", "close_result", "error"),
    [
        (1, 0, "Keyboard hook registration failed"),
        (0, 1, "Window-close hook registration failed"),
    ],
)
def test_run_raises_when_hook_registration_fails(
    make_window,
    keyboard_result,
    close_result,
    error,
):
    create_window, mlx = make_window
    mlx.mlx_key_hook.return_value = keyboard_result
    mlx.mlx_hook.return_value = close_result
    window = create_window()

    with pytest.raises(RuntimeError, match=error):
        window.run()

    mlx.mlx_loop.assert_not_called()


def test_close_releases_window_and_mlx_only_once(make_window):
    create_window, mlx = make_window
    window = create_window()

    window.close()
    window.close()

    mlx.mlx_destroy_window.assert_called_once_with(1, 2)
    mlx.mlx_release.assert_called_once_with(1)
