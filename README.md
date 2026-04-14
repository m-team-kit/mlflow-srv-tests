# mlflow-srv-tests

![PyPI version](https://img.shields.io/pypi/v/mlflow-srv-tests.svg)

A set of MLflow service tests (e.g. stress tests)

* [GitHub](https://github.com/m-team-kit/mlflow-srv-tests/) | [PyPI](https://pypi.org/project/mlflow-srv-tests/) | [Documentation](https://m-team-kit.github.io/mlflow-srv-tests/)
* Created by [Valentin Kozlov](https://github.com/vykozlov) | GitHub [@vykozlov](https://github.com/vykozlov) | PyPI [@vykozlov](https://pypi.org/user/vykozlov/)
* MIT License

## Features

* TODO

## Documentation

Documentation is built with [Zensical](https://zensical.org/) and deployed to GitHub Pages.

* **Live site:** https://m-team-kit.github.io/mlflow-srv-tests/
* **Preview locally:** `just docs-serve` (serves at http://localhost:8000)
* **Build:** `just docs-build`

API documentation is auto-generated from docstrings using [mkdocstrings](https://mkdocstrings.github.io/).

Docs deploy automatically on push to `main` via GitHub Actions. To enable this, go to your repo's Settings > Pages and set the source to **GitHub Actions**.

## Development

To set up for local development:

```bash
# Clone your fork
git clone git@github.com:your_username/mlflow-srv-tests.git
cd mlflow-srv-tests

# Install in editable mode with live updates
uv tool install --editable .
```

This installs the CLI globally but with live updates - any changes you make to the source code are immediately available when you run `mlflow_srv_tests`.

Run tests:

```bash
uv run pytest
```

Run quality checks (format, lint, type check, test):

```bash
just qa
```

## Author

mlflow-srv-tests was created in 2026 by Valentin Kozlov.

Built with [Cookiecutter](https://github.com/cookiecutter/cookiecutter) and the [audreyfeldroy/cookiecutter-pypackage](https://github.com/audreyfeldroy/cookiecutter-pypackage) project template.
