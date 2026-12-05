from aocd import data, submit

"""
[oct] [1->9] [*9] [*5] [/3] [6] [bksp] [9] [0->2]
"""


def at_most_three():
    nums = set()
    nums.add(0)

    for _ in range(3):
        new_nums = set()

        for num in nums:
            new_nums.add(int(oct(num)[2:]))

            new_num = []
            for c in str(num):
                if c == "1":
                    new_num.append("9")
                else:
                    new_num.append(c)
            new_nums.add(int("".join(new_num)))

            new_nums.add(num * 9)

            new_nums.add(num * 5)

            new_nums.add(num // 3)

            new_nums.add(int(str(num) + "6"))

            if num > 9:
                new_nums.add(int(str(num)[:-1]))

            new_nums.add(int(str(num) + "9"))

            new_num = []
            for c in str(num):
                if c == "0":
                    new_num.append("2")
                else:
                    new_num.append(c)
            new_nums.add(int("".join(new_num)))

        nums = new_nums

    return sum(nums)


def all_reachable():
    nums = set()
    nums.add(0)

    while True:
        new_nums = set()

        for num in nums:
            if num > 9999:
                continue

            new_nums.add(int(oct(num)[2:]))

            new_num = []
            for c in str(num):
                if c == "1":
                    new_num.append("9")
                else:
                    new_num.append(c)
            new_nums.add(int("".join(new_num)))

            new_nums.add(num * 9)

            new_nums.add(num * 5)

            new_nums.add(num // 3)

            new_nums.add(int(str(num) + "6"))

            if num > 9:
                new_nums.add(int(str(num)[:-1]))

            new_nums.add(int(str(num) + "9"))

            new_num = []
            for c in str(num):
                if c == "0":
                    new_num.append("2")
                else:
                    new_num.append(c)
            new_nums.add(int("".join(new_num)))

        if nums == new_nums:
            break
        nums = new_nums

    return sum([num for num in nums if num < 10000])


print(at_most_three())
print(all_reachable())
