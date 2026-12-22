# Python Practice and Experiments

A collection of Python exercises and early project work, including data structures and algorithms, object-oriented practice, and a supply-chain project.

## Repository guide

- [DSA](DSA): Python exercises; some files, including `stack.py`, are placeholders.
- [MLOps/oop](MLOps/oop): OOP assignment and practice scripts.
- [practice](practice): Additional Python practice.
- [supplychain-ai](supplychain-ai): Django project with its own requirements file and inventory app.
- [src](src) and [tests](tests): Source and test directories.

## Getting started

Explore the folders above to find the scripts or project you want to work with. The Django project lists its dependencies in supplychain-ai/requirements.txt; inspect its settings before running it locally.

## Run an example

From the repository root with Python installed, run `python DSA/binary.py`. The example searches for 60 and is expected to print index `5`.

## Inventory tests

The existing `tests/test_inventory.py` covers insufficient, excess, equal and negative stock using pytest.

In an isolated Python environment, install pytest with `python -m pip install pytest`. From the repository root, run `python -m pytest tests/test_inventory.py`. These instructions have not yet been verified in a clean environment.
