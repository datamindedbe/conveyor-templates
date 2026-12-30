# How to develop on these templates

To develop on these templates you need [uv](https://docs.astral.sh/uv/getting-started/installation/).
Set up a virtual environment with all the required packages and activate it:

```bash
make install
source .venv/bin/activate
```

uv installs the Python version of the `.python-version` file if you do not have it yet.

If you add a dependency, add it to the `requirements.in` file or the `dev-requirements.in` file and run:

```bash
make requirements
make install
```

To upgrade all dependencies to their latest version, run `make upgrade-requirements` instead of `make requirements`.

To run the tests, flake8 and black you can use the makefile:

```bash
make test
```

Alternatively, you can manually execute the commands that are defined there as well.
