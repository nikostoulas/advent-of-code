from math import prod
from helpers import read_input

SAMPLE = """57
57
55
57
76
78
57
45
43
78
43
76
43
78
57
45
57
76
43
43
76"""
nums = [int(n) for n in read_input(__file__, SAMPLE).splitlines()]

counts = {}
for num in nums:
    counts[num] = counts.get(num, 0) + 1

ranked = sorted(counts.items(), key=lambda kv: kv[1], reverse=True)

print(prod(num for num, _ in ranked[:3]))

print(prod(num for num, _ in ranked[-3:]))
