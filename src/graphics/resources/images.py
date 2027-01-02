"""Load and own the XPM images used by the graphics renderer."""

from mlx import Mlx


PACGUM_PATH = "assets/dot.xpm"
PACMAN_PATH = "assets/pacman.xpm"
WALL_PATH = "assets/wall.xpm"
SUPER_PACGUM_PATH = "assets/super_pacgum.xpm"
GHOST_PATHS = {
    "red": "assets/ghosts/red.xpm",
    "pink": "assets/ghosts/pink.xpm",
    "light_blue": "assets/ghosts/light_blue.xpm",
    "yellow": "assets/ghosts/yellow.xpm",
}


class ImageAssets:
    """Own the renderer's loaded image handles and release them together."""

    def __init__(self, mlx: Mlx, mlx_ptr: int) -> None:
        self.mlx = mlx
        self.mlx_ptr = mlx_ptr

        pacgum_image, self.pacgum_width, self.pacgum_height = (
            self.mlx.mlx_xpm_file_to_image(self.mlx_ptr, PACGUM_PATH)
        )
        if pacgum_image is None:
            raise RuntimeError(f"Could not load Pacgum image: {PACGUM_PATH}")
        self.pacgum_image = pacgum_image

        pacman_image, self.pacman_width, self.pacman_height = (
            self.mlx.mlx_xpm_file_to_image(self.mlx_ptr, PACMAN_PATH)
        )
        if pacman_image is None:
            raise RuntimeError(f"Could not load Pac-Man image: {PACMAN_PATH}")
        self.pacman_image = pacman_image

        wall_image, _, _ = self.mlx.mlx_xpm_file_to_image(
            self.mlx_ptr, WALL_PATH
        )
        if wall_image is None:
            raise RuntimeError(f"Could not load wall image: {WALL_PATH}")
        self.wall_image = wall_image

        (
            super_pacgum_image,
            self.super_pacgum_width,
            self.super_pacgum_height,
        ) = self.mlx.mlx_xpm_file_to_image(self.mlx_ptr, SUPER_PACGUM_PATH)
        if super_pacgum_image is None:
            raise RuntimeError(
                f"Could not load super-Pacgum image: {SUPER_PACGUM_PATH}"
            )
        self.super_pacgum_image = super_pacgum_image

        self.ghost_images = {}
        for name, path in GHOST_PATHS.items():
            image, width, height = self.mlx.mlx_xpm_file_to_image(
                self.mlx_ptr, path
            )
            if image is None:
                raise RuntimeError(f"Could not load ghost image: {path}")
            self.ghost_images[name] = (image, (width, height))

    def close(self) -> None:
        """Release all loaded images."""
        self.mlx.mlx_destroy_image(self.mlx_ptr, self.pacgum_image)
        self.mlx.mlx_destroy_image(self.mlx_ptr, self.pacman_image)
        self.mlx.mlx_destroy_image(self.mlx_ptr, self.wall_image)
        self.mlx.mlx_destroy_image(self.mlx_ptr, self.super_pacgum_image)
        for image, _size in self.ghost_images.values():
            self.mlx.mlx_destroy_image(self.mlx_ptr, image)
