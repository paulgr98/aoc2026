def import_ids(filename: str) -> list[int]:
    ids: list[int] = []
    with open(file=filename, encoding="utf-8") as file:
        for line in file:
            ids.append(int(line.strip()))

    return ids


def product(item_list: list) -> int:
    result = 1
    for item in item_list:
        result *= item
    return result


def main():
    ids = import_ids("day1/input.txt")

    ids_freq = {k: ids.count(k) for k in ids}
    ids_freq = {k: v for k, v in sorted(
        ids_freq.items(), key=lambda item: item[1], reverse=True)}

    top_ids = list(ids_freq.keys())[:3]
    print(product(top_ids))

    bottom_ids = list(ids_freq.keys())[-3:]
    print(product(bottom_ids))


if __name__ == "__main__":
    main()
