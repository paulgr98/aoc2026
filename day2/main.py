from math import ceil


def load_instructions(filename: str) -> str:
    with open(file=filename, encoding="utf-8") as file:
        instructions = file.read().strip()
    return instructions


def execute_next_instruction(waypoints: str, current_position: int, next_instruction: str) -> tuple[int, int]:
    instr_idx = waypoints.index(next_instruction, current_position + 1)
    return (instr_idx, instr_idx - current_position)


def optimize_max_distance(instructions: str) -> str:
    distances = {
        'o': 1,
        'y': 2,
        'g': 3,
        'b': 4,
        'v': 5,
        'r': 6
    }

    instr_dist = [(k, distances[k]) for k in instructions]
    instr_dist.sort(key=lambda pair: pair[1], reverse=True)
    return ''.join([i[0] for i in instr_dist])


def calc_total_distance(waypoints, instructions):
    total_travel = 0
    current_pos = 0
    for instr in instructions:
        current_pos, travel = execute_next_instruction(
            waypoints, current_pos, instr)
        total_travel += travel
        # print(f"{instr} -> at {current_pos} | travel: {travel}")
    return total_travel


def main():
    waypoints = "roygbv"
    instructions = load_instructions("day2/input.txt")
    waypoints *= ceil(len(instructions) / len(waypoints)) * len(instructions)

    total = calc_total_distance(waypoints, instructions)
    print(total)

    optimized = optimize_max_distance(instructions)
    total = calc_total_distance(waypoints, optimized)
    print(total)


if __name__ == "__main__":
    main()
