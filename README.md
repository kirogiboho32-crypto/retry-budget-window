# retry-budget-window

Sliding-window retry ratio guard that caps retries to a bounded share of live requests.

## Overview

`retry-budget-window` is a small, zero-dependency Python 3.10+ module designed to drop cleanly into backend services, CLI pipelines, and LLM/API integrations without pulling heavy framework dependencies.

## Quickstart

Copy `retry_budget.py` into your project or install directly from source:

```bash
git clone https://github.com/kirogiboho32-crypto/retry-budget-window.git
cd retry-budget-window
python -m py_compile retry_budget.py
```

Import `retry_budget` in Python:

```python
import retry_budget
```

## Requirements

- Python 3.10 or newer (standard library only)

## License

Released under the [MIT License](./LICENSE).
