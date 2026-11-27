import ast
import sys

from casebook.checklib import expect, run


def empty_returns_none(m):
    expect(m.average([]), None, "average([])")


def normal_average(m):
    expect(m.average([2.0, 4.0, 9.0]), 5.0, "average([2, 4, 9])")
    expect(m.average([7]), 7.0, "average([7])")


def signature_unchanged(m):
    import inspect

    params = list(inspect.signature(m.average).parameters)
    expect(params, ["values"], "parameters")


def standard_library_only(m):
    tree = ast.parse(open(m.__file__, encoding="utf-8").read())
    imported = {
        (node.module if isinstance(node, ast.ImportFrom) else alias.name).split(".")[0]
        for node in ast.walk(tree) if isinstance(node, (ast.Import, ast.ImportFrom))
        for alias in node.names
    }
    outside = sorted(imported - set(sys.stdlib_module_names))
    expect(outside, [], "imports outside the standard library")


run({
    "empty list returns None": empty_returns_none,
    "normal average": normal_average,
    "signature unchanged": signature_unchanged,
    "standard library only": standard_library_only,
})
