import sys
from parce import parse, Config

def main():
    raw_config = parse(sys.argv[1])
    config = Config.model_validate(raw_config)
    print(config.lives)
if __name__ == "__main__":
    try:
        main()
    except Exception as e:
        print(f"An error occurred: {e}")
        # sys.exit(1)