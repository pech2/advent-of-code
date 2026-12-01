from collections import Counter

from aocd import data


def common(nums):
    counter = Counter()
    for num in nums:
        counter[num] += 1
    freq = [k[0] for k in sorted(counter.items(), key=lambda x: (x[1], x[0]))]
    return freq


nums = [int(x) for x in data.strip().split("\n")]
counts = common(nums)
print(counts[-2] * counts[-1] * counts[-3])
print(counts[0] * counts[1] * counts[2])
