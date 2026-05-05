# Price Utilities Library

This repository contains reusable pricing utilities for internal projects at PriceFixers.

The goal is to centralise pricing logic so that behaviour remains consistent across systems.

Current implementation:

- `calculate_total(price, tax_rate, discount=0)`
  - Applies discount before tax
  - Includes tax
  - Returns a value rounded to 2 decimal places

## Development Workflow

The `main` branch represents the latest stable version of the library.

Development does **not** happen directly on `main`.

Each task should be implemented on its own feature branch and proposed back to `main` through a pull request.

Branch naming convention:

```

feature/<short-description>

```

Merges into `main` must be intentional and reviewed.

## Current Tasks

### Feature: Currency Formatting Utility

Add a new module:

```

utils/formatting.py

```

Implement:

```python
def format_currency(amount, currency):
    ...
```

The function should return a formatted string including the currency code and a value rounded to two decimal places.

### Feature: Validation Utilities

Add a new module:

```
utils/validation.py
```

Implement reusable validation helpers:

```python
def validate_percentage(value):
    ...

def validate_non_negative(value):
    ...
```

Raise `ValueError` when validation fails.

## Expectations

* Keep changes focused on the feature you are implementing.
* Do not modify unrelated functionality.
* Keep `main` stable
