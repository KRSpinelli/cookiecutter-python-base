# {{ cookiecutter.project_name }}

{{ cookiecutter.description }}

## Setup

uv sync --extra dev

## RUN

uv run python -m {{ cookiecutter.package_name }}.main

{% if cookiecutter.include_cli == "yes" %}

uv run {{ cookiecutter.package_name }}

{% endif %}

## Test

uv run pytest

## Lint and format

uv run ruff check .
uv run ruff format .

## Type check

uv run mypy src


