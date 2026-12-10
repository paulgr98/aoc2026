import re
from collections import deque


class REqual(str):
    def __eq__(self, pattern):
        self.match = re.fullmatch(pattern, self)
        return self.match is not None


def load_buttons(filename: str) -> list[str]:
    buttons = ""
    with open(file=filename, encoding="utf-8") as file:
        raw_buttons = file.read()
    buttons = re.findall(r"\[(.+?)\]", raw_buttons)
    return buttons


def get_result(buttons: list[str]) -> int:
    visited = {0}
    value_pushes = deque([(0, 0)])

    while value_pushes:
        value, depth = value_pushes.popleft()

        if depth == 20:
            continue

        for button in buttons:
            new_value = execute_button(button, value)

            if len(str(new_value)) > 4:
                continue

            if new_value not in visited:
                visited.add(new_value)
                value_pushes.append([new_value, depth + 1])

    return sum(visited)


def execute_button(button: str, screen: int) -> int:
    btn = REqual(button)
    match btn:
        case r"([1-9])":
            a = int(btn.match.group(1))
            if screen == 0:
                screen = a
            else:
                screen = int(f'{screen}{a}')

        case r"\*([1-9])":
            a = int(btn.match.group(1))
            screen *= a

        case r"/([1-9])":
            a = int(btn.match.group(1))
            screen //= a

        case r"([0-9])->([0-9])":
            a = int(btn.match.group(1))
            b = int(btn.match.group(2))
            screen = int(str(screen).replace(str(a), str(b)))

        case r"oct":
            oct_screen = str(oct(screen))
            screen = int(oct_screen[2:])

        case r"bksp":
            screen_list = [d for d in str(screen)]
            screen_list.pop()
            screen = ''.join(screen_list) if len(screen_list) > 0 else 0

        case _:
            print(f"Error. Wrong pattern: {button}")

    return int(screen)


def main():
    buttons = load_buttons("day5/input.txt")
    print(buttons)
    result = get_result(buttons)
    print(result)


if __name__ == "__main__":
    main()
