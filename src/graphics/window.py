""" Pacman windwow module """

# pyright: reportMissingImports=false
# pylint: disable=import-error
from mlx import Mlx

ESCAPE_KEYCODE = 65307
WINDOW_CLOSE_EVENT = 33


class GameWindow:
    """ Game window class """

    def __init__(self, width: int, height: int, title: str):
        self.width = width
        self.height = height
        self.mlx = Mlx()
        mlx_ptr = self.mlx.mlx_init()
        if mlx_ptr is None:
            raise RuntimeError("MLX initialization failed")
        self.mlx_ptr: int = mlx_ptr

        window_ptr = self.mlx.mlx_new_window(mlx_ptr, width, height, title)
        if window_ptr is None:
            self.mlx.mlx_release(self.mlx_ptr)
            raise RuntimeError("Window creation failed")
        self.window_ptr: int = window_ptr
        self._closed = False

    def run(self) -> None:
        """ Run the game window """
        if self.mlx.mlx_key_hook(
            self.window_ptr,
            self._handle_key,
            None,
        ) != 0:
            raise RuntimeError("Keyboard hook registration failed")

        if self.mlx.mlx_hook(
            self.window_ptr,
            WINDOW_CLOSE_EVENT,
            0,
            self._handle_window_close,
            None,
        ) != 0:
            raise RuntimeError("Window-close hook registration failed")

        self.mlx.mlx_loop(self.mlx_ptr)

    def _handle_key(self, keycode: int, callback_data: object) -> None:
        _ = callback_data
        if keycode == ESCAPE_KEYCODE:
            self.mlx.mlx_loop_exit(self.mlx_ptr)

    def _handle_window_close(self, callback_data: object) -> None:
        _ = callback_data
        self.mlx.mlx_loop_exit(self.mlx_ptr)

    def close(self) -> None:
        """ Close the game window """
        if self._closed:
            return

        self._closed = True
        self.mlx.mlx_destroy_window(self.mlx_ptr, self.window_ptr)
        self.mlx.mlx_release(self.mlx_ptr)
