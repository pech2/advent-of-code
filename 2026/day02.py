from collections import Counter
from itertools import cycle

from aocd import data, submit

PATTERN = "roygbv"


def get_distance(program):
    pattern_cycle = cycle(PATTERN)
    next(pattern_cycle)
    distance = 0
    for waypoint in program.strip():
        distance += 1
        for color in pattern_cycle:
            if waypoint == color:
                break
            distance += 1

    return distance


color_map = {
    "r": 0,
    "o": 1,
    "y": 2,
    "g": 3,
    "b": 4,
    "v": 5,
}
dist_map = {
    0: "r",
    1: "o",
    2: "y",
    3: "g",
    4: "b",
    5: "v",
}


def get_distance2(program):
    program = program.strip()
    steps = len(program)
    counter = Counter(program)
    current_color = "r"
    distance = 0

    while steps > 0:
        for i in range(6):
            current_color_index = color_map[current_color]
            next_color_index = current_color_index - i
            if next_color_index < 0:
                next_color_index += 6

            dist_color = dist_map[next_color_index]
            if dist_color in counter:
                next_distance = color_map[dist_color] - color_map[current_color]
                if next_distance < 1:
                    next_distance += 6
                counter[dist_color] -= 1
                distance += next_distance
                current_color = dist_color
                steps -= 1
                counter += Counter()

                break

    return distance
