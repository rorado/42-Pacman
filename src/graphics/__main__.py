
from .window import GameWindow

def main():
    window = GameWindow(800, 600, "PAC-MAN")

    try:
        window.run()
    finally:
        window.close()


if __name__ == "__main__":
    main()
