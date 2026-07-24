.PHONY: install run test test-integration clean

install:
	python -m venv .venv
	@echo "Активируйте окружение и выполните: pip install -r requirements.txt"

run:
	python main.py

test:
	pytest

test-integration:
	pytest -m integration

clean:
	rm -rf downloads reports __pycache__ .pytest_cache