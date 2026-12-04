from collections import Counter
from itertools import cycle

from aocd import data, submit


def is_match(pattern, barcode):
    for a, b in zip(cycle(pattern), barcode):
        if b == "?":
            continue
        if a != b:
            return False
    return True


def count_instruction(barcode):
    counter = Counter(barcode)
    if "?" in counter:
        del counter["?"]
    if len(counter) < 2:
        return 1

    for instruction_length in range(len(counter), len(barcode)):
        permutations = [[]]
        for i in range(instruction_length):
            new_permutations = []
            for permutation in permutations:
                for color in counter:
                    new_permutations.append(permutation + [color])
            permutations = new_permutations
        for permutation in permutations:
            if is_match(permutation, barcode):
                return instruction_length

    return len(barcode)


def count_instructions(barcodes):
    count = 0
    barcodes = barcodes.strip().split("\n")
    for barcode in barcodes:
        barcode_count = count_instruction3(barcode)
        print(barcode, barcode_count)
        count += barcode_count
    return count


def count_instruction2(barcode):
    counter = Counter(barcode)
    if "?" in counter:
        del counter["?"]
    if len(counter) < 2:
        return 1

    for instruction_length in range(len(counter), len(barcode)):
        permutations = [[]]
        for i in range(instruction_length):
            new_permutations = []
            if barcode[i] == "?":
                for permutation in permutations:
                    for color in counter:
                        new_permutations.append(permutation + [color])
            else:
                for permutation in permutations:
                    new_permutations.append(permutation + [barcode[i]])
            permutations = new_permutations
        for permutation in permutations:
            if is_match(permutation, barcode):
                return instruction_length

    return len(barcode)


def count_instruction3(barcode):
    for window in range(1, len(barcode)):
        match = True
        for window_index in range(window + 1):
            if not match:
                break
            char = barcode[window_index]
            new_window_index = window_index
            while new_window_index + window < len(barcode):
                new_window_index += window
                if char == "?":
                    char = barcode[new_window_index]

                if (
                    char == "?"
                    or barcode[new_window_index] == "?"
                    or char == barcode[new_window_index]
                ):
                    continue
                else:
                    match = False
                    break
        if match:
            return window
    return len(barcode)


def count_instructions2(barcodes):
    lines = barcodes.strip().split("\n")
    barcode = "".join(lines)
    barcode_count = count_instruction3(barcode)
    return barcode_count


barcodes = """rgbrgbrgbr
?rv
o??v???y
??bg?v??
??b?????
???"""

# Part 1
print(count_instructions(barcodes))
part1 = count_instructions(data)
print(part1)

# Part 2
barcode2 = """rro??
?g
?g???
??r?????
??g?
??
yy?v?o
???v
b?g??
?y??v?or
????r?o
??
?????
?r??v?r"""
print(count_instructions2(barcode2))
part2 = count_instructions2(data)
print(part2)
