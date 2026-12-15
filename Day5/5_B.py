#Brute force bude nejlehčí, jelikož máme jen 9x9x9 možných kombinací tak to nebude náročné na počítač
#Hodně krátky puzzle input, dá se manuálně změnit

def get_operation(instruction,equation):
    if instruction[0].isnumeric():
        if len(instruction) == 4:
                equation = equation.replace(instruction[0], instruction[3])
        else:
            equation = instruction[0] if equation == "0" else equation + instruction[0]
    else:
        match instruction[0]:
            case "*":
                equation = str(int(equation) * int(instruction[1]))
            case "/":
                equation = str(int(equation) // int(instruction[1]))
            case "b":
                equation = equation[:-1] or "0"
            case "o":
                equation = f"{(int(equation)):o}"
    return equation



with open("input.txt", "r") as file:
    data = file.read().split()

found_answers = {0}
pending = [0]

while pending: #BFS z odpovědí co jsme našli ze kterého se dostaneme an další čísla
    current = pending.pop()

    for button in data:
        instruction = button[1:-1]
        result = int(get_operation(instruction, str(current)))

        if result > 9999 or result in found_answers:
            continue

        found_answers.add(result)
        pending.append(result)

print(sum(found_answers))