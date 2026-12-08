#!/usr/bin/env bash
# Copyright (c) 2023-2024 Datalayer, Inc.
#
# BSD 3-Clause License

set -euo pipefail

python -m pip install -e ".[lint,typing]"
mypy jupyter_mimetypes
ruff check .
mdformat --check *.md
pipx run 'validate-pyproject[all]' pyproject.toml
