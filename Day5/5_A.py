#Brute force bude nejlehčí, jelikož máme jen 9x9x9 možných kombinací tak to nebude náročné na počítač
#Hodně krátky puzzle input
#o hodně lehčí než 4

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
    data = file.read().replace("\n","").split(" ")

starting_data = [a for a in data if (len(a) == 3 and a[1].isnumeric()) or a[2] == "-"]
pos2_data = [e for e in data if (len(e) != 6)]
data.append("") #Allow for the 3rd slot to be empty
#108 possible combinations, really easily brute forceable. Code still works even with larger inputs. Limit to number of inputs is 38, so this puzzle is made for brute forcing
perms = []
found_answers = set()

for first in starting_data:
    perms.append([first])

    for second in pos2_data:
        perms.append([first, second])

        for third in data:
            perms.append([first, second, third])

for sequence in perms:
    equation = "0"

    for button in sequence:
        instruction = button[1:-1]
        equation = get_operation(instruction, equation)

    found_answers.add(int(equation))

print(sum(found_answers))