.PHONY: build

build:

requirements:
	uv pip compile requirements.in --python-version 3.13 -o requirements.txt
	uv pip compile dev-requirements.in --python-version 3.13 -o dev-requirements.txt

upgrade-requirements:
	uv pip compile requirements.in --python-version 3.13 --upgrade -o requirements.txt
	uv pip compile dev-requirements.in --python-version 3.13 --upgrade -o dev-requirements.txt

install:
	python -m venv venv
	( \
       . venv/bin/activate; \
       pip install -r requirements.txt; \
       pip install -r dev-requirements.txt; \
       pip install -e .; \
    )

lint:
	. venv/bin/activate; \
	python3 -m black src; \
	python3 -m flake8 src; \
	python3 -m isort src; \
	python3 -m mypy src; \