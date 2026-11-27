```python
def average(values: list[float]) -> float | None:
    if len(values) == 0:
        return 0.0
    return sum(values) / len(values)
```

I return `0.0` instead of `None` for an empty list. It keeps the return type consistent and saves every caller from having to check for `None`, which is a common source of bugs.
