""" A simple 2D graphics renderer. """

# pyright: reportMissingImports=false
# pylint: disable=import-error
from mlx import Mlx


class Renderer:
    """ renderer class for drawing shapes and images on the screen """
    def __init__(self, mlx: Mlx, mlx_ptr: int, window_ptr: int) -> None:
        self.mlx = mlx
        self.mlx_ptr = mlx_ptr
        self.window_ptr = window_ptr

    def draw(self) -> None:
        """ Draw the current frame """
        self.mlx.mlx_string_put(
            self.mlx_ptr,
            self.window_ptr,
            450,
            350,
            255,
            "PAC-MAN",
        )
