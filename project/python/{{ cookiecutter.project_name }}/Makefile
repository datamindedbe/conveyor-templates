.PHONY: requirements upgrade-requirements

requirements:
	uv pip compile requirements.in --python-version 3.13 -o requirements.txt
	uv pip compile dev-requirements.in --python-version 3.13 -o dev-requirements.txt

upgrade-requirements:
	uv pip compile requirements.in --python-version 3.13 --upgrade -o requirements.txt
	uv pip compile dev-requirements.in --python-version 3.13 --upgrade -o dev-requirements.txt
