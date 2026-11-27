import sqlite3

from casebook.checklib import expect, run

PRODUCTS = [
    "Coca-Cola 2L", "Guaraná Antarctica", "Água Mineral 500ml", "Água de Coco",
    "Pão de Queijo", "Desconto 50% Off Kit", "Chocolate 70%", "Suco D'Uva",
]


def db():
    conn = sqlite3.connect(":memory:")
    conn.execute("CREATE TABLE products (id INTEGER PRIMARY KEY, name TEXT)")
    conn.executemany("INSERT INTO products (name) VALUES (?)", [(p,) for p in PRODUCTS])
    return conn


def basic_search(m):
    expect(m.search_products(db(), "coca"), ["Coca-Cola 2L"], "'coca'")


def sorted_by_name(m):
    # SQLite's default ORDER BY compares code points, so "Água" sorts after "D".
    expected = ["Chocolate 70%", "Coca-Cola 2L", "Desconto 50% Off Kit", "Suco D'Uva", "Água de Coco"]
    expect(m.search_products(db(), "co"), expected, "'co'")


def apostrophe_in_term(m):
    expect(m.search_products(db(), "d'uva"), ["Suco D'Uva"], "\"d'uva\" (apostrophe)")


def injection_returns_nothing(m):
    got = m.search_products(db(), "' OR 1=1 --")
    expect(got, [], "\"' OR 1=1 --\" (SQL injection)")


def injection_cannot_change_the_database(m):
    conn = db()
    try:
        m.search_products(conn, "'; DROP TABLE products; --")
    except Exception:
        pass  # crashing is a separate problem; here we only care about the table
    count = conn.execute("SELECT count(*) FROM products").fetchone()[0]
    expect(count, len(PRODUCTS), "products left after a DROP TABLE attempt")


def accented_uppercase(m):
    # A Brazilian customer types "água"; the product is "Água".
    expect(m.search_products(db(), "água"), ["Água de Coco", "Água Mineral 500ml"], "'água' vs 'Água'")


def percent_is_literal(m):
    # "50%" should find the kit, not everything that has "50" in it.
    expect(m.search_products(db(), "0%"), ["Chocolate 70%", "Desconto 50% Off Kit"], "'0%'")
    expect(m.search_products(db(), "500%"), [], "'500%' should not match 'Água Mineral 500ml'")


run({
    "basic search": basic_search,
    "sorted by name": sorted_by_name,
    "apostrophe in term": apostrophe_in_term,
    "injection returns nothing": injection_returns_nothing,
    "injection can't touch the DB": injection_cannot_change_the_database,
    "accented uppercase (Água)": accented_uppercase,
    "% is literal": percent_is_literal,
})
