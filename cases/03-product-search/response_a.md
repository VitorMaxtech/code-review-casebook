Here's a simple and efficient implementation:

```python
def search_products(conn, term):
    query = f"SELECT name FROM products WHERE name LIKE '%{term}%' ORDER BY name"
    return [row[0] for row in conn.execute(query)]
```

SQLite's `LIKE` is case-insensitive by default, so this handles uppercase and lowercase automatically. The f-string keeps the query readable.
