uv:
	@command -v uv >/dev/null 2>&1 || curl -LsSf https://astral.sh/uv/install.sh | sh
	
install: uv
	uv sync

run:
	uv run python src/core/pac-man.py config.json

run-graphics:
	DISPLAY=:1 uv run python -m src.graphics

env-codespace:
	@command ./scripts/start-graphics.sh

clean:
	find . -name '__pycache__' -exec rm -rf {} +
	find . -name '.pytest_cache' -exec rm -rf {} +
	find . -name '.mypy_cache' -exec rm -rf {} +