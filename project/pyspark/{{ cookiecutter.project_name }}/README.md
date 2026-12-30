# {{ cookiecutter.project_name|capitalize}}

## Prerequisites

- [pyenv](https://github.com/pyenv/pyenv) (recommended)
- [uv](https://docs.astral.sh/uv/getting-started/installation/), to compile the requirements
- Java 17 or 21, to run Spark locally

## Project Structure

```bash
root/
 |-- dags/
 |   |-- project.py
 |-- src/
 |   |-- project/
 |   |-- |-- common/
 |   |-- |-- |-- spark.py
 |   |-- |-- jobs/
{%- if "batch" in cookiecutter.project_type %}
 |   |-- |-- transformations/
 |   |-- app.py
{%- endif %}
{%- if "streaming" in cookiecutter.project_type %}
 |   |-- streaming_app.py
{%- endif %}
 |-- tests/
 |   |-- common/
 |   |-- | -- spark.py
 |   Dockerfile
 |   setup.py
```

The main Python module contains the ETL job `app.py`. By default `app.py` accepts a number of arguments:
- `--date` the execution date
- `--env` the environment we are executing in
- `--jobs` one or more jobs that needs to be executed

## Concepts

### Pin your python dependencies
In building your Python application and its dependencies for production, you want to make sure that your builds are predictable and deterministic.
 Therefore, always pin your dependencies. You can read more in the article: [Better package management](https://nvie.com/posts/better-package-management/)

You define your dependencies in the `requirements.in` file.
This file can then be compiled into the `requirements.txt` file by running the command `make requirements` from your shell, which uses [uv](https://docs.astral.sh/uv/).

This compilation step makes sure every dependency gets pinned in the `requirements.txt` file,
ensuring that project won't break because of transitive dependencies being silently updated.
When a dependency does need to be updated, you can update the `requirements.in` file and re-compile it.
With this method, package updates always happen as a conscious decision by the developer.

The `Makefile` compiles for the Python version of the Docker image, so it does not matter which Python version you have installed locally.
Change it there when you change the Python version of your project.

### Adding another job to the spark application

If you want to run another job in your spark application create a file like app.py. You should:

- Use argparse (or something similar) to parse argument to pass to your job
- Have a main function that can be called
- Make sure you have `if __name__ == "__main__"` construct in your file like below
- Use your job file in the dag

The following python snippet makes sure that if you call this module from the command lind that the main() function will be
executed:

```python
if __name__ == "__main__":
    main()
```

## Commands
Setup virtual environment:
- `pyenv local` to use a correct python version
- `python -m venv venv` to create a virtual environment
- `source ./venv/bin/activate` to activate the virtual environment

Tasks:
- `pip install -r requirements.txt` to install dependencies
- `pip install -r dev-requirements.txt` to install development dependencies
- `pip install -e .` to install the project in editable mode
- `python -m pytest --cov=src tests` runs all the tests and check coverage
- `python -m black dags src tests --check` checks PEP8 compliance issues
- `python -m black dags src tests` fixes PEP8 compliance issues
- `make requirements` if you add new requirements, this regenerates `requirements.txt` and `dev-requirements.txt`
- `make upgrade-requirements` upgrades all requirements to their latest version

{%- if "streaming" in cookiecutter.project_type %}

## Streaming in production

Streaming was enabled when rendering the template. To make your project run reliably in production there is
one important thing you need to change. You should always enable a checkpoint location for every query
you are running. The checkpoint location allows your application to recover in the event of a failure or
intentional shutdown (For example when doing a deploy of a new version). To know more about checkpointing
and its limitations check the spark document about it:
[https://spark.apache.org/docs/latest/structured-streaming-programming-guide.html#recovering-from-failures-with-checkpointing](https://spark.apache.org/docs/latest/structured-streaming-programming-guide.html#recovering-from-failures-with-checkpointing)


{%- endif %}