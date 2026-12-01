"""Run the latest Python solution: the highest dN.py in the highest src/yYYYY.

python main.py            run it (as if executed directly)
python main.py --sample   run it on the sample input
python main.py --test     run its test_* functions
python main.py -y 2025 -d 3   run a specific solution (either flag is optional)
"""

import argparse
import re
import runpy
import sys
import traceback
from pathlib import Path

SRC = Path(__file__).resolve().parent / "src"


def number(path: Path, prefix: str) -> int:
    match = re.fullmatch(rf"{prefix}(\d+)", path.stem)
    return int(match.group(1)) if match else -1


def find_solution(year: int | None = None, day: int | None = None) -> Path:
    """Pick src/yYYYY/dN.py; a missing year/day defaults to the latest one."""
    years = [p for p in SRC.iterdir() if p.is_dir() and number(p, "y") >= 0]
    if year is not None:
        years = [p for p in years if number(p, "y") == year]
    for year_dir in sorted(years, key=lambda p: number(p, "y"), reverse=True):
        days = [p for p in year_dir.glob("d*.py") if number(p, "d") >= 0]
        if day is not None:
            days = [p for p in days if number(p, "d") == day]
        if days:
            return max(days, key=lambda p: number(p, "d"))
    wanted = f"src/y{year or 'YYYY'}/d{day or 'N'}.py"
    sys.exit(f"No Python solution found matching {wanted}")


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])  # type: ignore
    parser.add_argument("-y", "--year", type=int, help="year (default: latest)")
    parser.add_argument("-d", "--day", type=int, help="day (default: latest)")
    parser.add_argument("--test", action="store_true", help="run test_* functions")
    parser.add_argument("--sample", action="store_true", help="use the sample input")
    args = parser.parse_args()
    # Leave only what the solution/helpers care about (e.g. --sample) in argv.
    sys.argv = [sys.argv[0]] + (["--sample"] if args.sample else [])
    return args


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
    args = parse_args()
    solution = find_solution(args.year, args.day)
    print(f"Running {solution.relative_to(SRC.parent)}", file=sys.stderr)
    sys.path.insert(0, str(solution.parent))
    if args.test:
        sys.exit(run_tests(solution))
    runpy.run_path(str(solution), run_name="__main__")
