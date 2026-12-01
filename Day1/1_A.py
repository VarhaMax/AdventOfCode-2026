with open("input.txt", "r") as file:
    data = [int(line.strip()) for line in file]
most_common = {} # Použití dictionary, kde každý klíč je číslo (neměnná hodnota) a hodnota je počet výskytů tohoto čísla v datech.
for num in data:
    for number in data:
        most_common[number] = most_common.get(number, 0) + 1 # Aktualizuje číslo v dictionary, pokud existuje přidá 1 k počtu, nebo nastaví na 1, pokud neexistuje.
biggest_nums = (sorted(most_common, key=most_common.get, reverse=True)[:3]) # Seřadí dictionary podle velikosti klíčů, užití reverse aby vrátilo 3 největší čísla z dictionary, slicing použit aby uložilo pouze 3.
print(biggest_nums[0] * biggest_nums[1] * biggest_nums[2])