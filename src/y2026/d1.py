from math import prod

from helpers import puzzle_input, read_input, sample_input, submit


def ranked(data: str) -> list[tuple[int, int]]:
    counts = {}
    for num in (int(n) for n in data.splitlines()):
        counts[num] = counts.get(num, 0) + 1
    return sorted(counts.items(), key=lambda kv: kv[1], reverse=True)


def part1(data: str) -> int:
    return prod(num for num, _ in ranked(data)[:3])


def part2(data: str) -> int:
    return prod(num for num, _ in ranked(data)[-3:])


def test_sample():
    data = sample_input()
    assert part1(data) == 186276
    assert part2(data) == 193050


def test_input():
    data = puzzle_input()
    assert part1(data) == 66505852
    assert part2(data) == 192262290


if __name__ == "__main__":
    data = read_input()
    submit(part1(data), 1)
    submit(part2(data), 2)
