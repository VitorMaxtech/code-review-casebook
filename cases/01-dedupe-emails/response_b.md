```python
def dedupe_emails(emails: list[str]) -> list[str]:
    seen: set[str] = set()
    result: list[str] = []
    for email in emails:
        cleaned = email.strip()
        key = cleaned.lower()
        if key not in seen:
            seen.add(key)
            result.append(cleaned)
    return result
```

How it works:

- `cleaned` is the address with surrounding whitespace removed. That's the version we keep.
- `key` is the lowercased version, used only to detect duplicates.
- The `seen` set makes each lookup O(1), so the whole function is O(n), and since we append in the loop, the original order is preserved.

Example:

```
>>> dedupe_emails(["Ana@Mail.com", " bia@mail.com", "ana@mail.com ", "BIA@MAIL.COM"])
['Ana@Mail.com', 'bia@mail.com']
```
