""" Pacman windwow module """

# pyright: reportMissingImports=false
# pylint: disable=import-error
from mlx import Mlx


class GameWindow:
    """ Game window class """

    def __init__(self, width: int, height: int, title: str):
        self.mlx = Mlx()

        self.mlx_ptr = self.mlx.mlx_init()
        if self.mlx_ptr is None:
            raise RuntimeError("MLX initialization failed")

        self.window_ptr = self.mlx.mlx_new_window(
            self.mlx_ptr,
            width,
            height,
            title
        )
        if self.window_ptr is None:
            self.mlx.mlx_release(self.mlx_ptr)
            raise RuntimeError("Window creation failed")

    def run(self):
        """ Run the game window """
        self.mlx.mlx_loop(self.mlx_ptr)

    def close(self):
        """ Close the game window """
        self.mlx.mlx_destroy_window(self.mlx_ptr, self.window_ptr)
        self.mlx.mlx_release(self.mlx_ptr)
