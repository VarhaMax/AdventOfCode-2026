with open("input.txt", "r") as file:
    data = list(file.read().strip())
    if not data:
        print("Input file is empty.")
        exit()
#V ideálním případě bude list seřazen takhle, jelikož vždy se buď posune o 6 znaků, nebo při jiným písmenu o 5 znaků
correct_data = ["r","v","b","g","y","o"]
#Seřadíme podle correct_data listu. lambda funkce tu získá index každého písmena v correct_data a podle toho seřadí data.
data = sorted(data, key= lambda x: correct_data.index(x))
#Zbytek kódu se nemění.
let_to_num = {
    "r": 1,
    "o": 2,
    "y": 3,
    "g": 4,
    "b": 5,
    "v": 6
}
if data[0] == "r":
    sum = 6
else:
    sum = (let_to_num.get(data[0]) - let_to_num.get("r"))
for let_index in range(1, len(data)):
    if let_to_num.get(data[let_index - 1]) > let_to_num.get(data[let_index]) or let_to_num.get(
            data[let_index - 1]) == let_to_num.get(data[let_index]):
        sum += (6 - let_to_num.get(data[let_index - 1]) + let_to_num.get(data[let_index]))
    else:
        sum += (let_to_num.get(data[let_index]) - let_to_num.get(data[let_index - 1]))
print(sum)