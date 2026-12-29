# Python-Learning-Lab

A collection of Python learning projects and practice exercises covering data structures and algorithms, object-oriented programming, SQL, and Django.

## Repository contents

- [`DSA/`](DSA/): data structures and algorithm exercises.
- [`MLops/`](MLops/), [`OOP/`](OOP/), and [`practice/`](practice/): Python practice and object-oriented examples.
- [`python/`](python/): Python fundamentals, including exception handling.
- [`SQL/`](SQL/): example queries for filtering, sorting, aggregation, and other SQL basics.
- [`Notes/`](Notes/): study notes.
- [`supplychain-ai/`](supplychain-ai/): an early Django inventory project.
- [`src/`](src/) and [`tests/`](tests/): project source and tests.

## Run an example

Run this from the repository root with Python installed:

```bash
python DSA/binary_search/01_revision.py
```

It prints the indexes for a found value, a missing value, and an empty list:

```text
5
-1
-1
```

## Run the inventory tests

Install pytest in your Python environment, then run:

```bash
python -m pip install pytest
python -m pytest tests/test_inventory.py
```
