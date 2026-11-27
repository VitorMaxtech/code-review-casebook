"""Tiny helpers shared by the Python check scripts.

A check script receives the path of the extracted code, loads it, runs named
checks and prints the results as JSON for run_checks.py to collect.
"""

import importlib.util
import json
import sys
import traceback
from collections.abc import Callable
from types import ModuleType


def load(path: str) -> ModuleType:
    spec = importlib.util.spec_from_file_location("response", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def run(checks: dict[str, Callable[[ModuleType], None]]) -> None:
    """Runs each check against the response module and prints one JSON report."""
    path = sys.argv[1]
    results = []
    try:
        module = load(path)
    except Exception as e:  # the response doesn't even import: every check fails
        detail = f"could not load the code: {type(e).__name__}: {e}"
        results = [{"name": name, "ok": False, "detail": detail} for name in checks]
        print(json.dumps(results))
        return

    for name, check in checks.items():
        try:
            check(module)
            results.append({"name": name, "ok": True, "detail": ""})
        except AssertionError as e:
            results.append({"name": name, "ok": False, "detail": str(e)})
        except Exception as e:
            last = traceback.extract_tb(e.__traceback__)[-1]
            results.append({"name": name, "ok": False,
                            "detail": f"crashed: {type(e).__name__}: {e} (line {last.lineno})"})
    print(json.dumps(results))


def expect(actual, expected, context: str = "") -> None:
    """assert with a message a reviewer can paste into a review."""
    if actual != expected:
        prefix = f"{context}: " if context else ""
        raise AssertionError(f"{prefix}expected {expected!r}, got {actual!r}")
