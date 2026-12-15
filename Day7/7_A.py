with open("input.txt", "r") as file:
    data = file.read().splitlines()

def get_coords(name):
    if name in found_pos:
        return found_pos[name]
    elif instructions.get(name)[0] == "given":
        found_pos[name] = instructions[name][1]
        return found_pos[name]
    elif instructions.get(name)[0] == "offset":
        coordinates = get_coords(instructions[name][1])
        found_pos[name] = (coordinates[0] + instructions[name][2][0], coordinates[1] + instructions[name][2][1])
        return found_pos[name]
    elif instructions.get(name)[0] == "between":
        first = get_coords(instructions[name][1][0])
        second = get_coords(instructions[name][1][1])
        found_pos[name] = ((first[0] + second[0]) // 2, (first[1] + second[1]) // 2)
        return found_pos[name]

instructions = {}
found_pos = {}

for line in data:
    line = line.strip()
    name, rule = line.split(" is ", 1)

    if rule.startswith("at "):
        coordinates = rule.removeprefix("at ")
        x, y = map(int, coordinates.split(","))
        instructions[name] = ["given", (x, y)]

    elif rule.startswith("between "):
        first, second = rule.removeprefix("between ").split(" and ")
        instructions[name] = ["between", (first, second)]

    elif " from " in rule:
        offset, reference = rule.split(" from ")
        dx, dy = map(int, offset.split(","))
        instructions[name] = ["offset", reference, (dx, dy)]

print(get_coords("SHOVEL"))
print(instructions)

#Check documentation for explanation