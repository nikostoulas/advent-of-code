"""Run the latest Python solution: the highest dN.py in the highest src/yYYYY.

python main.py            run it (as if executed directly)
python main.py --sample   run it on the sample input
python main.py --test     run its test_* functions
"""

import re
import runpy
import sys
import traceback
from pathlib import Path

SRC = Path(__file__).resolve().parent / "src"


def number(path: Path, prefix: str) -> int:
    match = re.fullmatch(rf"{prefix}(\d+)", path.stem)
    return int(match.group(1)) if match else -1


def latest_solution() -> Path:
    years = [p for p in SRC.iterdir() if p.is_dir() and number(p, "y") >= 0]
    for year in sorted(years, key=lambda p: number(p, "y"), reverse=True):
        days = [p for p in year.glob("d*.py") if number(p, "d") >= 0]
        if days:
            return max(days, key=lambda p: number(p, "d"))
    sys.exit("No Python solution found under src/yYYYY/dN.py")


def run_tests(solution: Path) -> int:
    module = runpy.run_path(str(solution), run_name="__test__")
    tests = {n: f for n, f in module.items() if n.startswith("test_") and callable(f)}
    if not tests:
        print("No test_* functions found")
        return 1

    failed = 0
    for name, test in tests.items():
        try:
            test()
            print(f"PASS {name}")
        except Exception:
            failed += 1
            print(f"FAIL {name}")
            traceback.print_exc()
    print(f"\n{len(tests) - failed} passed, {failed} failed")
    return 1 if failed else 0


if __name__ == "__main__":
    solution = latest_solution()
    print(f"Running {solution.relative_to(SRC.parent)}", file=sys.stderr)
    sys.path.insert(0, str(solution.parent))
    if "--test" in sys.argv:
        sys.exit(run_tests(solution))
    runpy.run_path(str(solution), run_name="__main__")
