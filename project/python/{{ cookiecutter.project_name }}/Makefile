.PHONY: install requirements upgrade-requirements

python_version:=$(shell cat .python-version)

install:
	uv venv --allow-existing
	uv pip install -r requirements.txt -r dev-requirements.txt -e .

requirements:
	uv pip compile requirements.in --python-version $(python_version) -o requirements.txt
	uv pip compile dev-requirements.in --python-version $(python_version) -o dev-requirements.txt

upgrade-requirements:
	uv pip compile requirements.in --python-version $(python_version) --upgrade -o requirements.txt
	uv pip compile dev-requirements.in --python-version $(python_version) --upgrade -o dev-requirements.txt
