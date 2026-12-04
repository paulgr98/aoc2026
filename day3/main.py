
def import_map(filename: str) -> list[list[str]]:
    tree_map: list[list[str]] = []
    with open(file=filename, encoding="utf-8") as file:
        for line in file:
            row = [c for c in line.strip()]
            tree_map.append(row)
    return tree_map


def print_map(tree_map: list[list[str]]) -> None:
    for row in tree_map:
        for col in row:
            print(f'{col} ', end="")
        print()


def count_rects(tree_map: list[list[str]]) -> int:
    rect_count = 0
    tree_pos = set(map_tree_positions(tree_map))

    for first in tree_pos:
        for second in tree_pos:
            if first is second:
                continue
            if search_for_square(first, second, tree_pos):
                rect_count += 1

    # print(tree_pos)
    return rect_count


FOUND_SQUARES = []


def search_for_square(first: tuple[int, int],
                      second: tuple[int, int],
                      tree_positions: set[tuple[int, int]]
                      ) -> bool:
    global FOUND_SQUARES

    dx = second[0] - first[0]
    dy = second[1] - first[1]

    potential_3rd = (
        first[0] - dy,
        first[1] + dx
    )

    potential_4th = (
        second[0] - dy,
        second[1] + dx
    )

    square = sorted([
        first,
        second,
        potential_3rd,
        potential_4th
    ])

    if len(set(square)) != 4:
        return False

    found = (
        potential_3rd in tree_positions
        and potential_4th in tree_positions
        and square not in FOUND_SQUARES
    )

    if found:
        FOUND_SQUARES.append(square)

    return found


def get_horizontal_distance(first: tuple[int, int], second: tuple[int, int]) -> int:
    return abs(second[1] - first[1])


def get_vertical_distance(first: tuple[int, int], second: tuple[int, int]) -> int:
    return abs(second[0] - first[0])


def map_tree_positions(tree_map: list[list[str]]) -> list[tuple]:
    tree_pos = []
    for i, row in enumerate(tree_map):
        for j, col in enumerate(row):
            if col == '#':
                tree_pos.append((i, j))
    return tree_pos


def main():
    tree_map = import_map("day3/input.txt")
    # print_map(tree_map)
    print(count_rects(tree_map))
    # for sq in FOUND_SQUARES:
    #     print(sq)


if __name__ == "__main__":
    main()
