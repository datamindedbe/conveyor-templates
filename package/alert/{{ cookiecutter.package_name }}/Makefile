.PHONY: build requirements upgrade-requirements install lint

python_version:=$(shell cat .python-version)

build:

requirements:
	uv pip compile requirements.in --python-version $(python_version) -o requirements.txt
	uv pip compile dev-requirements.in --python-version $(python_version) -o dev-requirements.txt

upgrade-requirements:
	uv pip compile requirements.in --python-version $(python_version) --upgrade -o requirements.txt
	uv pip compile dev-requirements.in --python-version $(python_version) --upgrade -o dev-requirements.txt

install:
	uv venv --allow-existing
	uv pip install -r requirements.txt -r dev-requirements.txt -e .

lint:
	. .venv/bin/activate; \
	python3 -m black src; \
	python3 -m flake8 src; \
	python3 -m isort src; \
	python3 -m mypy src; \