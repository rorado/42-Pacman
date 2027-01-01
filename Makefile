uv:
	@command -v uv >/dev/null 2>&1 || curl -LsSf https://astral.sh/uv/install.sh | sh
	
install: uv
	uv sync

run:
	uv run python -m src.core.pac-man config.json

run-graphics:
	DISPLAY=:1 uv run python -m src.graphics

env-codespace:
	@command ./scripts/start-graphics.sh

lint:
	uv run flake8 src
	uv run mypy src \
		--warn-return-any \
		--warn-unused-ignores \
		--ignore-missing-imports \
		--disallow-untyped-defs \
		--check-untyped-defs

test:
	uv run python -m pytest --maxfail=1 --disable-warnings -q

clean:
	find . -name '__pycache__' -exec rm -rf {} +
	find . -name '.pytest_cache' -exec rm -rf {} +
	find . -name '.mypy_cache' -exec rm -rf {} +
