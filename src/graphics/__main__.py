""" Main entry point for the graphics module. """


from .window import GameWindow
from .renderer import Renderer


def main():
    """ Main function to run the graphics module """
    window = GameWindow(1200, 800, "PAC-MAN")

    try:
        renderer = Renderer(
            window.mlx,
            window.mlx_ptr,
            window.window_ptr
        )
        renderer.draw()
        window.run()
    except RuntimeError as exc:
        print(f"runtime error: {exc}")
    finally:
        window.close()


if __name__ == "__main__":
    print("Starting the graphics module...")
    main()
