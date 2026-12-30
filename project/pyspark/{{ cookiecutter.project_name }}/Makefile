.PHONY: requirements upgrade-requirements

requirements:
	uv pip compile requirements.in --python-version 3.14 -o requirements.txt
	uv pip compile dev-requirements.in --python-version 3.14 -o dev-requirements.txt

upgrade-requirements:
	uv pip compile requirements.in --python-version 3.14 --upgrade -o requirements.txt
	uv pip compile dev-requirements.in --python-version 3.14 --upgrade -o dev-requirements.txt
