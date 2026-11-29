.PHONY: install run debug clean lint help

help:
	@echo "Pac-Man Makefile targets:"
	@echo "  make install      - Install dependencies"
	@echo "  make run          - Run game"
	@echo "  make debug        - Run with pdb debugger"
	@echo "  make clean        - Remove cache and temp files"
	@echo "  make lint         - Run flake8 and mypy"

install:
	@echo "=== Installing dependencies ==="
	@if ! command -v uv >/dev/null 2>&1; then \
		echo "uv not found. Installing via pip..."; \
		pip install uv; \
	fi
	uv sync

run:
	@echo "Running Pac-Man..."
	@echo "TODO"

clean:
	@echo "Cleaning up..."
	find . -type d -name "__pycache__" -exec rm -rf {} +
	find . -type d -name ".mypy_cache" -exec rm -rf {} +
	find . -type d -name ".pytest_cache" -exec rm -rf {} +
	find . -type f -name "*.pyc" -delete

debug:
	@echo "Running Pac-Man in debug mode..."
	uv run python3 -m pdb src.main

lint:
	@echo "Running flake8..."
	uv run flake8 src/
	@echo "Running mypy..."
	uv run mypy src/ --warn-return-any --warn-unused-ignores --ignore-missing-imports --disallow-untyped-defs --check-untyped-defs
