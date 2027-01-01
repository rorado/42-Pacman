from unittest.mock import Mock, call

from src.graphics.resources.images import (
    PACGUM_PATH,
    SUPER_PACGUM_PATH,
    WALL_PATH,
    ImageAssets,
)


def test_image_assets_load_expected_images_and_release_them():
    mlx = Mock()
    mlx.mlx_xpm_file_to_image.side_effect = [
        ("pacgum-image", 6, 4),
        ("wall-image", 32, 32),
        ("super-pacgum-image", 12, 10),
    ]
    assets = ImageAssets(mlx, 7)

    assert mlx.mlx_xpm_file_to_image.call_args_list == [
        call(7, PACGUM_PATH),
        call(7, WALL_PATH),
        call(7, SUPER_PACGUM_PATH),
    ]
    assert assets.pacgum_image == "pacgum-image"
    assert (assets.pacgum_width, assets.pacgum_height) == (6, 4)
    assert assets.wall_image == "wall-image"
    assert assets.super_pacgum_image == "super-pacgum-image"
    assert (assets.super_pacgum_width, assets.super_pacgum_height) == (12, 10)

    assets.close()

    assert mlx.mlx_destroy_image.call_args_list == [
        call(7, "pacgum-image"),
        call(7, "wall-image"),
        call(7, "super-pacgum-image"),
    ]
