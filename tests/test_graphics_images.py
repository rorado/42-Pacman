from unittest.mock import Mock, call

from src.graphics.resources.images import (
    GHOST_PATHS,
    PACMAN_PATH,
    PACGUM_PATH,
    SUPER_PACGUM_PATH,
    WALL_PATH,
    ImageAssets,
)


def test_image_assets_load_expected_images_and_release_them():
    mlx = Mock()
    mlx.mlx_xpm_file_to_image.side_effect = [
        ("pacgum-image", 6, 4),
        ("pacman-image", 16, 16),
        ("wall-image", 32, 32),
        ("super-pacgum-image", 12, 10),
        ("red-ghost-image", 16, 16),
        ("pink-ghost-image", 16, 16),
        ("blue-ghost-image", 16, 16),
        ("yellow-ghost-image", 16, 16),
    ]
    assets = ImageAssets(mlx, 7)

    assert mlx.mlx_xpm_file_to_image.call_args_list == [
        call(7, PACGUM_PATH),
        call(7, PACMAN_PATH),
        call(7, WALL_PATH),
        call(7, SUPER_PACGUM_PATH),
        *[call(7, path) for path in GHOST_PATHS.values()],
    ]
    assert assets.pacgum_image == "pacgum-image"
    assert (assets.pacgum_width, assets.pacgum_height) == (6, 4)
    assert assets.pacman_image == "pacman-image"
    assert (assets.pacman_width, assets.pacman_height) == (16, 16)
    assert assets.wall_image == "wall-image"
    assert assets.super_pacgum_image == "super-pacgum-image"
    assert (assets.super_pacgum_width, assets.super_pacgum_height) == (12, 10)
    assert assets.ghost_images == {
        "red": ("red-ghost-image", (16, 16)),
        "pink": ("pink-ghost-image", (16, 16)),
        "light_blue": ("blue-ghost-image", (16, 16)),
        "yellow": ("yellow-ghost-image", (16, 16)),
    }

    assets.close()

    assert mlx.mlx_destroy_image.call_args_list == [
        call(7, "pacgum-image"),
        call(7, "pacman-image"),
        call(7, "wall-image"),
        call(7, "super-pacgum-image"),
        call(7, "red-ghost-image"),
        call(7, "pink-ghost-image"),
        call(7, "blue-ghost-image"),
        call(7, "yellow-ghost-image"),
    ]
