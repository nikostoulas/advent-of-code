from math import prod
from helpers import read_input, submit

nums = [int(n) for n in read_input().splitlines()]

counts = {}
for num in nums:
    counts[num] = counts.get(num, 0) + 1

ranked = sorted(counts.items(), key=lambda kv: kv[1], reverse=True)

submit(prod(num for num, _ in ranked[:3]), 1)

submit(prod(num for num, _ in ranked[-3:]), 2)
