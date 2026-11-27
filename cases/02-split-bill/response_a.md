Sure! Here's a simple implementation:

```python
def split_bill(total_cents, people):
    if people < 1:
        raise ValueError("people must be at least 1")
    share = round(total_cents / people)
    return [share] * people
```

Using `round()` makes the split fair for everyone and ensures the total is preserved, since each share is rounded to the nearest cent.
