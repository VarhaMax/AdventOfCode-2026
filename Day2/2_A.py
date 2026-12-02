with open("input.txt", "r") as file:
    data = list(file.read().strip())
    if not data:
        print("Input file is empty.")
        exit()
#Konverze všech písmen na čísla, jelikož výsledek potřebuje sumu.
let_to_num = {
    "r": 1,
    "o": 2,
    "y": 3,
    "g": 4,
    "b": 5,
    "v": 6
}
#První sum musíme udělat přes samostatný if statement, jelikož v cyklu by to volalo poslední index v listu, i když jsme vždy na 'r'
if data[0] == "r":
    sum = 6
else:
    sum = (let_to_num.get(data[0]) - let_to_num.get("r"))
for let_index in range(1, len(data)):
    #Jestli je předchozí písmeno dále v patternu 'roygbv' než aktuální písmeno, nebo jsou písmena stejná, tak se přičte délka od konce patternu plus délka od začátku
    if let_to_num.get(data[let_index - 1]) > let_to_num.get(data[let_index]) or let_to_num.get(data[let_index - 1]) == let_to_num.get(data[let_index]):
        sum += (6 - let_to_num.get(data[let_index - 1]) + let_to_num.get(data[let_index]))
    # Jestli je předchozí písmeno před aktuálním písmenem v patternu 'roygbv', tak se přičte vzdálenost těchto 2 písmen
    else:
        sum += (let_to_num.get(data[let_index]) - let_to_num.get(data[let_index - 1]))
print(sum)