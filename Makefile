.PHONY: help install dev test build run clean

help:
@echo "Desktop Agent - Development Commands"
@echo ""
@echo "install     Install production dependencies"
@echo "dev         Install development dependencies"
@echo "test        Run tests"
@echo "build       Build application"
@echo "run         Run application"
@echo "clean       Clean build artifacts"

install:
pip install -r requirements.txt

dev:
pip install -r requirements-dev.txt
pre-commit install

test:
python -m pytest src/tests/ -v --cov=src --cov-report=html

build:
cd scripts && python build_installer.py

run:
python src/main.py

clean:
rm -rf build/
rm -rf dist/
rm -rf *.egg-info
rm -rf .pytest_cache
rm -rf .coverage
rm -rf htmlcov/
find . -type d -name __pycache__ -exec rm -rf {} +
find . -type f -name "*.pyc" -delete
