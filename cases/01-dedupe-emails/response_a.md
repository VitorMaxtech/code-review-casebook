Here's a clean and efficient solution:

```python
def dedupe_emails(emails):
    """Remove duplicate emails (case-insensitive). Runs in O(n)."""
    return list(set(email.lower() for email in emails))
```

Using a set gives us O(n) performance, and converting to lowercase makes the comparison case-insensitive. This handles all duplicate cases efficiently.
