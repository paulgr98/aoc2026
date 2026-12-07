
def load_barcodes(filename: str) -> list[str]:
    barcodes = []
    with open(file=filename, encoding="utf-8") as file:
        for code in file:
            barcodes.append(code.strip())
    return [''.join(barcodes)]


def get_result(barcodes: list[str]) -> int:
    sum = 0
    for code in barcodes:
        min_instr = count_min_instr(code)
        print(f"{code} -> {min_instr}")
        sum += min_instr
    return sum


def count_min_instr(barcode: str) -> int:
    for k in range(1, len(barcode) + 1):
        if is_k_possible(k, barcode):
            return k
    return 0


def is_k_possible(k: int, barcode: str) -> bool:
    for c in range(k):
        colors = {
            barcode[pos]
            for pos in range(c, len(barcode), k)
            if barcode[pos] != '?'
        }

        if len(colors) > 1:
            return False

    return True


def main():
    barcodes = load_barcodes("day4/input.txt")
    print(get_result(barcodes))


if __name__ == "__main__":
    main()
