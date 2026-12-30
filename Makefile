.PHONY: install requirements upgrade-requirements test flake8 black

python_version:=$(shell cat .python-version)

install:
	uv venv --allow-existing
	uv pip install -r requirements.txt -r dev-requirements.txt

requirements:
	uv pip compile requirements.in --python-version $(python_version) -o requirements.txt
	uv pip compile dev-requirements.in --python-version $(python_version) -c requirements.txt -o dev-requirements.txt

upgrade-requirements:
	uv pip compile requirements.in --python-version $(python_version) --upgrade -o requirements.txt
	uv pip compile dev-requirements.in --python-version $(python_version) --upgrade -c requirements.txt -o dev-requirements.txt

test: flake8 black
	. .venv/bin/activate; pytest tests

flake8:
	. .venv/bin/activate; flake8 tests

black:
	. .venv/bin/activate; black tests
