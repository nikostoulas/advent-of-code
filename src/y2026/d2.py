from helpers import puzzle_input, read_input, sample_input, submit


def part1(program: str) -> int:
    waypoints = sample_input()
    (position, length) = (0, len(waypoints))
    for next in program:
        position += 1
        color = waypoints[position % length]
        while next != color:
            position += 1
            color = waypoints[position % length]

    return position


def part2(data: str) -> int:
    program = rearrange(data)
    return part1(program)


def rearrange(data) -> str:
    sample_repeat = "roygbv"
    new_data = [
        sample_repeat[i] * data.count(sample_repeat[i]) for i in range(0, -6, -1)
    ]
    return "".join(new_data)


def test_sample():
    assert part1("obbvb") == 16
    assert part1("roygbv") == 11
    assert part1("vbgyor") == 30
    assert part1("vvvvvv") == 35

    assert part2("rybryb") == 32
    assert part2("vrvbvg") == 33
    assert part2("groovyyoyo") == 55
    assert part2("roygbvroygbvroygbv") == 103


def test_input():
    data = puzzle_input()
    assert part1(data) == 3701
    assert part2(data) == 6091


if __name__ == "__main__":
    data = read_input()
    submit(part1(data), 1)
    submit(part2(data), 2)
