with open("input.txt", "r") as file:
    data = file.read().splitlines()
paths = {}
out_layer = []

def make_out_layer():
    for numbers, connectors in paths.items():
        if len(connectors) == 2 or len(connectors) == 3:
            out_layer.append(numbers)
def delete_out_layer():
    for number in out_layer:
        del paths[number]
        for connector in paths.values():
            if number in connector:
                connector.remove(number)

for line in data:
    number, connectors = line.split("-")
    number = number.strip()
    connectors = connectors.split(",")
    if number not in paths:
        paths[number] = []
    for connector in connectors:
        connector = connector.strip()
        paths[number].append(connector)
        if connector not in paths:
            paths[connector] = []
        paths[connector].append(number)
while len(paths) != 1:
    make_out_layer()
    delete_out_layer()
    out_layer = []
print(paths)

#Vezmeme celej čtverec, vlastně má vrstvy, vždycky nějaké vnitřní, a jednu venkovní. Venkovní vždy odřežu a pak se dostanu ke středu