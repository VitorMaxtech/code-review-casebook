Always pass user input as a **parameter**, never inside the SQL string. That's what protects you from SQL injection:

```python
def search_products(conn, term):
    pattern = f"%{term}%"
    rows = conn.execute(
        "SELECT name FROM products WHERE name LIKE ? ORDER BY name",
        (pattern,),
    )
    return [name for (name,) in rows]
```

The `?` placeholder makes `sqlite3` send `term` as data, so even input like `' OR 1=1 --` is treated as plain text. `LIKE` is case-insensitive in SQLite, so "coca" also finds "Coca-Cola".
