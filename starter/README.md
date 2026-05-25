# Personal Finance Manager

A Python application demonstrating foundational object-oriented design patterns for managing personal finances.

## Overview

This application helps users:
- Track income and expenses through transactions
- Monitor their current balance (using Singleton pattern)
- Receive alerts when balance falls below a threshold (using Observer pattern)
- Integrate third-party/external transactions (using Adapter pattern)
- Create transactions through a centralized factory (using Factory pattern)

## Design Patterns

### Singleton Pattern
**Purpose:** Ensure only one `Balance` instance exists throughout the application.

**Implementation:** `balance/balance.py`

The `Balance` class uses `__new__` and a class-level `_instance` variable to guarantee a single instance. Access it via `Balance.get_instance()`.

```python
balance = Balance.get_instance()
balance.add_income(100)
```

### Observer Pattern
**Purpose:** Notify subscribers when the balance changes or falls below a threshold.

**Implementation:** `balance/balance_observer.py`

- `IBalanceObserver`: Abstract interface defining the `update(balance, transaction)` method
- `PrintObserver`: Logs all balance changes to console
- `LowBalanceAlertObserver`: Alerts when balance drops below a configurable threshold

```python
observer = LowBalanceAlertObserver(threshold=100)
balance.register_observer(observer)
```

### Adapter Pattern
**Purpose:** Convert external transaction formats into the application's internal `Transaction` format.

**Implementation:** `transaction/transaction_adapter.py`

The `TransactionAdapter` converts `ExternalFreelanceIncome` objects (third-party format) into standard `Transaction` objects.

```python
external = ExternalFreelanceIncome(500, "INV-123", "Project work")
adapter = TransactionAdapter(external)
transaction = adapter.to_transaction()
```

### Factory Pattern (Additional Pattern)
**Purpose:** Centralize transaction creation with validation and easy extension.

**Implementation:** `transaction/transaction_factory.py`

**Justification:** The Factory pattern provides:
- Single point for validation (positive amounts)
- Easy extension for new transaction types
- Cleaner client code
- Better testability with dependency injection

```python
income = TransactionFactory.create_income(100)
expense = TransactionFactory.create_expense(50)
adapted = TransactionFactory.from_external(external_transaction)
```

## Project Structure

```
starter/
├── main.py                              # Entry point demonstrating all patterns
├── README.md                            # This file
├── balance/
│   ├── balance.py                       # Singleton Balance class
│   ├── balance_observer.py              # Observer interface and implementations
│   ├── test_balance.py                  # Balance unit tests
│   └── test_balance_observer.py         # Observer unit tests
└── transaction/
    ├── transaction.py                   # Transaction model
    ├── transaction_category.py          # TransactionCategory enum
    ├── transaction_adapter.py           # Adapter pattern implementation
    ├── transaction_factory.py           # Factory pattern implementation
    ├── external_income_transaction.py   # External transaction format
    ├── test_transaction.py              # Transaction unit tests
    ├── test_transaction_adapter.py      # Adapter unit tests
    └── test_transaction_factory.py      # Factory unit tests
```

## Requirements

- Python 3.10+
- (Optional) [uv](https://github.com/astral-sh/uv) for fast dependency management

## How to Run

**Using uv (recommended):**
```bash
cd starter
uv run python main.py
```

**Using Python directly:**
```bash
cd starter
python3 main.py
```

**Expected output:**
```
============================================================
Personal Finance Manager
============================================================

Registering observers...
- PrintObserver registered
- LowBalanceAlertObserver registered (threshold: $100)

------------------------------------------------------------
Creating transactions...
------------------------------------------------------------

Adapting external freelance income (Adapter pattern)...
- Adapted: Invoice INV-98765 - Mobile App Project

------------------------------------------------------------
Applying transactions...
------------------------------------------------------------

[PrintObserver] Income of $100 applied. New balance: $100.00
[PrintObserver] Expense of $50 applied. New balance: $50.00
[ALERT] Balance $50.00 is below threshold $100!
[PrintObserver] Income of $200 applied. New balance: $250.00
...
```

## How to Run Tests

**Using uv with pytest (recommended):**
```bash
cd starter
uv sync          # Install dependencies (first time only)
uv run pytest -v
```

**Using Python with unittest:**
```bash
cd starter
python3 -m unittest discover -v
```

**Run specific test modules:**
```bash
# With pytest
uv run pytest balance/test_balance.py -v

# With unittest
python3 -m unittest balance.test_balance -v
```

## Test Summary

| Module | Test File | Tests |
|--------|-----------|-------|
| Transaction | test_transaction.py | 3 |
| Adapter | test_transaction_adapter.py | 1 |
| Balance | test_balance.py | 8 |
| Observer | test_balance_observer.py | 1 |
| Factory | test_transaction_factory.py | 5 |

**Total: 18 tests**

## Code Style

- Follows PEP 8 guidelines
- Type hints throughout
- Google-style docstrings with Args, Returns, Raises sections
- snake_case for functions/variables, PascalCase for classes

## Reflection

See [REFLECTION.md](REFLECTION.md) for a detailed explanation of the design patterns used, why each was chosen, and the trade-offs encountered during implementation.
