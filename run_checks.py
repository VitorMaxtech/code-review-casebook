"""Runs every case's checks against response A and response B.

    python3 run_checks.py            summary table
    python3 run_checks.py -v         plus the detail of every failing check
    python3 run_checks.py 03 -v      only case 03

DEVNOTE 03: a review claim like "this loses the order" is only as good as the
evidence behind it. These checks are that evidence.
"""

import json
import re
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent
CASES = ROOT / "cases"
FENCE = re.compile(r"```(python|javascript|js)\n(.*?)```", re.DOTALL)


def extract_code(response_md: Path) -> tuple[str, str]:
    """The first fenced code block of a response, and its language."""
    match = FENCE.search(response_md.read_text(encoding="utf-8"))
    if not match:
        raise ValueError(f"{response_md.name}: no ```python or ```javascript block")
    lang = "python" if match.group(1) == "python" else "javascript"
    return lang, match.group(2)


def run_check(case_dir: Path, response: str) -> list[dict]:
    lang, code = extract_code(case_dir / f"response_{response}.md")
    suffix = ".py" if lang == "python" else ".js"
    with tempfile.NamedTemporaryFile("w", suffix=suffix, delete=False, encoding="utf-8") as f:
        f.write(code)
        code_path = f.name
    try:
        if lang == "python":
            cmd = [sys.executable, str(case_dir / "check.py"), code_path]
            env = {"PYTHONPATH": str(ROOT), "PATH": "/usr/bin:/bin"}
        else:
            cmd = ["node", str(case_dir / "check.mjs"), code_path]
            env = None
        proc = subprocess.run(cmd, capture_output=True, text=True, timeout=30, env=env)
        if proc.returncode != 0 or not proc.stdout.strip():
            return [{"name": "check script", "ok": False, "detail": proc.stderr.strip()[-500:]}]
        return json.loads(proc.stdout.strip().splitlines()[-1])
    finally:
        Path(code_path).unlink(missing_ok=True)


def main() -> None:
    args = [a for a in sys.argv[1:] if not a.startswith("-")]
    verbose = "-v" in sys.argv
    case_dirs = sorted(d for d in CASES.iterdir() if d.is_dir() and (not args or d.name.startswith(args[0])))

    print(f"{'case':<26} {'A':>7} {'B':>7}")
    print("-" * 42)
    for case_dir in case_dirs:
        results = {r: run_check(case_dir, r) for r in ("a", "b")}
        score = lambda rs: f"{sum(r['ok'] for r in rs)}/{len(rs)}"
        print(f"{case_dir.name:<26} {score(results['a']):>7} {score(results['b']):>7}")
        if verbose:
            for r, rs in results.items():
                for res in rs:
                    if not res["ok"]:
                        print(f"    {r.upper()} ✗ {res['name']}: {res['detail']}")
            print()


if __name__ == "__main__":
    main()
