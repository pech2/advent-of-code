from aocd import data, submit


def count_sq(grid):
    forest = grid.strip().split("\n")
    width = len(forest)
    height = len(forest[0])
    trees = 0

    for x in range(width - 1):
        for y in range(height - 1):
            for side in range(1, min(width - x, height - y)):
                if (
                    forest[x][y]
                    == forest[x + side][y]
                    == forest[x][y + side]
                    == forest[x + side][y + side]
                    == "#"
                ):
                    trees += 1
    return trees


def count_sq2(grid):
    forest = grid.strip().split("\n")
    width = len(forest)
    height = len(forest[0])
    trees = 0

    for x in range(width - 1):
        for y in range(height - 1):
            for side_x in range(1, width):
                if x + side_x >= width:
                    break
                for side_y in range(height):
                    if y + side_y >= height:
                        break

                    if (
                        x < 0
                        or x + side_x - side_y < 0
                        or x + side_x < 0
                        or x + side_x - side_y - side_x < 0
                        or x >= width
                        or x + side_x - side_y >= width
                        or x + side_x >= width
                        or x + side_x - side_y - side_x >= width
                    ):
                        break

                    if (
                        y < 0
                        or y + side_y < 0
                        or y + side_y + side_x < 0
                        or y + side_y + side_x - side_y < 0
                        or y >= height
                        or y + side_y >= height
                        or y + side_y + side_x >= height
                        or y + side_y + side_x - side_y >= height
                    ):
                        break

                    if (
                        forest[x][y]
                        == forest[x + side_x][y + side_y]
                        == forest[x + side_x - side_y][y + side_y + side_x]
                        == forest[x + side_x - side_y - side_x][
                            y + side_y + side_x - side_y
                        ]
                        == "#"
                    ):
                        trees += 1
    return trees


print(
    count_sq2("""#...#
.....
.....
.....
#...#""")
)
print(
    count_sq2(""".#...
....#
.....
#....
...#.""")
)
print(
    count_sq2("""..#..
.....
#...#
.....
..#..""")
)
print(
    count_sq2("""....#..
.......
#......
.......
......#
.......
..#....""")
)
print(
    count_sq2("""#..#..#
.......
.......
#..#..#
.......
.......
#..#..#""")
)
print(
    count_sq2("""..#....
....#..
.#....#
...#...
#....#.
..#....
....#..""")
)
print(
    count_sq2("""#.###
.##.#
##.##
.#.#.
.##.#""")
)
print(
    count_sq2("""#######
#######
#######
#######
#######
#######
#######""")
)


submit(count_sq2(data))
