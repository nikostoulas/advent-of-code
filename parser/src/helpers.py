import inspect
import re
import sys
import urllib.error
import urllib.parse
import urllib.request
from html import unescape
from pathlib import Path

USER_AGENT = "advent-of-code personal helpers (python urllib)"


def input_file(caller_file: Path, suffix: str = "") -> Path:
    """.data/yYYYY/dD{suffix}.txt for a solution file at src/yYYYY/dD.py."""
    return (
        caller_file.parents[2]
        / ".data"
        / caller_file.parent.name
        / f"{caller_file.stem}{suffix}.txt"
    )


def read_input(sample: str | None = None) -> str:
    """Return the real input, or the sample when --sample is passed.

    The real input is downloaded and cached in .data/yYYYY/dD.txt if missing.
    With --sample and no explicit sample, the first example block is scraped
    from the puzzle page and cached in .data/yYYYY/dD.sample.txt.
    """
    caller_file = Path(inspect.stack()[1].filename).resolve()
    if "--sample" in sys.argv:
        return sample if sample is not None else fetch_sample(caller_file)
    return fetch_input(caller_file)


def sample_input() -> str:
    """Return the scraped/cached sample, regardless of --sample (for tests)."""
    return fetch_sample(Path(inspect.stack()[1].filename).resolve())


def puzzle_input() -> str:
    """Return the real/cached input, regardless of --sample (for tests)."""
    return fetch_input(Path(inspect.stack()[1].filename).resolve())


def fetch_input(caller_file: Path) -> str:
    cache = input_file(caller_file)
    if cache.exists():
        return cache.read_text().strip()

    year, day = _year_day(caller_file)
    print(f"Downloading input for {year} day {day}...", file=sys.stderr)
    data = _request(
        caller_file.parents[2], f"https://adventofcode.com/{year}/day/{day}/input"
    ).strip()
    cache.parent.mkdir(parents=True, exist_ok=True)
    cache.write_text(data)
    return data


def fetch_sample(caller_file: Path) -> str:
    cache = input_file(caller_file, ".sample")
    if cache.exists():
        return cache.read_text().strip()

    year, day = _year_day(caller_file)
    html = _request(
        caller_file.parents[2], f"https://adventofcode.com/{year}/day/{day}"
    )
    # Prefer the first block after "for example", else the first block at all.
    block = r"<pre><code>(.*?)</code></pre>"
    example = re.search(r"for example", html, re.IGNORECASE)
    match = (
        example and re.compile(block, re.DOTALL).search(html, example.end())
    ) or re.search(block, html, re.DOTALL)
    if not match:
        raise ValueError(f"No example block found for {year} day {day}")
    sample = unescape(re.sub(r"<[^>]+>", "", match.group(1))).strip()

    cache.parent.mkdir(parents=True, exist_ok=True)
    cache.write_text(sample)
    return sample


def _year_day(caller_file: Path) -> tuple[int, int]:
    """Derive (year, day) from a path like src/y2026/d1.py."""
    year = re.fullmatch(r"y(\d+)", caller_file.parent.name)
    day = re.fullmatch(r"d(\d+)", caller_file.stem)
    if not year or not day:
        raise ValueError(f"Cannot infer year/day from {caller_file}")
    return int(year.group(1)), int(day.group(1))


def _session_token(root: Path) -> str:
    return (root / "aoc-client" / ".session").read_text().strip()


def _request(root: Path, url: str, data: dict | None = None) -> str:
    req = urllib.request.Request(
        url,
        data=urllib.parse.urlencode(data).encode() if data else None,
        headers={"Cookie": f"session={_session_token(root)}", "User-Agent": USER_AGENT},
    )
    with urllib.request.urlopen(req) as resp:
        return resp.read().decode()


def submit(solution, part: int) -> str | None:
    """Print the solution and ask whether to submit it to Advent of Code.

    Year and day are inferred from the calling file (src/yYYYY/dD.py).
    Submission is skipped when running with --sample.
    """
    caller_file = Path(inspect.stack()[1].filename).resolve()
    print(f"Part {part}: {solution}")

    if "--sample" in sys.argv:
        return None

    answer = input("Press enter to skip or type anything to submit answer: ")
    if not answer.strip():
        return None

    year, day = _year_day(caller_file)
    try:
        html = _request(
            caller_file.parents[2],
            f"https://adventofcode.com/{year}/day/{day}/answer",
            {"level": part, "answer": str(solution)},
        )
    except urllib.error.HTTPError as e:
        print(f"Submission failed: HTTP {e.code}")
        return None

    main = re.search(r"<main>(.*?)</main>", html, re.DOTALL)
    text = unescape(re.sub(r"<[^>]+>", "", main.group(1) if main else html)).strip()
    text = re.sub(r"\s+", " ", text)
    print(text)
    return text
