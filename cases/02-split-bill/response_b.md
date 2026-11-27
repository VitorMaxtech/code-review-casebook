```python
def split_bill(total_cents: int, people: int) -> list[int]:
    if people < 1:
        raise ValueError("people must be at least 1")
    base, remainder = divmod(total_cents, people)
    return [base + 1 if i < remainder else base for i in range(people)]
```

`divmod` gives the whole-cent share and the leftover cents in one step. The leftover (always less than `people`) is handed out one cent at a time to the first people, so the shares always add up to the total. For example, R$ 100,00 among 3 people gives `[3334, 3333, 3333]`.
