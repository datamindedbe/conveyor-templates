#!/usr/bin/env python
import shutil

MANIFEST = "manifest.yml"

conveyor_managed_role = "{{ cookiecutter.conveyor_managed_role }}" == "True"
cloud = "{{ cookiecutter.cloud }}"
dev_environment = "{{ cookiecutter.dev_environment }}"


def cleanup_resources():
    if not conveyor_managed_role or cloud == "azure":
        shutil.rmtree("resources")


def cleanup_development_environment():
    match dev_environment:
        case "local":
            shutil.rmtree(".devcontainer")
        case "codespaces" | "all":
            pass


if __name__ == "__main__":
    cleanup_resources()
    cleanup_development_environment()
