from collections import deque

with open("input.txt", "r") as file:
    data = file.read().splitlines()

paths = {}
corners = []
coordinates = {}

def get_xy(distances_corner_a, distances_corner_b, target):
    x = (distances_corner_a.get(target) - distances_corner_b.get(target) + 40) / 2
    y = distances_corner_a.get(target) - x
    return (x, y)

def bfs(start, connections):
    distances = {start: 0}
    pending = deque([start])

    while pending:
        current = pending.popleft()
        for neighbor in connections[current]:
            if neighbor in distances:
                continue

            distances[neighbor] = distances[current] + 1
            pending.append(neighbor)
    return distances

def check(positions):
    if positions.get("1") != (47, 30):
        return False
    if positions.get("2") != (29, 59):
        return False
    if positions.get("3") != (56, 35):
        return False
    return True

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

for spot in paths:
    if len(paths[spot]) == 2:
        corners.append(spot)
#A = (0, 0)
#B = (40, 0)
#distance_from_A = x + y
#distance_from_B = (40-x) + y
# (x + y) - (40 - x) + y)
#x + y - (40 - x) - y
#x + y - 40 + x - y
#2x - 40 = distance_from_A - distnace_from_B
#2x = distance_from_A - distance_from_B + 40
#x = (distance_from_A - distance_from_B + 40) / 2
#distance_from_A = x + y
#distance_from_A - x = y
#x = (distance_from_A - distance_from_B + 40) / 2
#y = distance_from_A - x
distances_from_A = bfs(corners[0], paths)
if distances_from_A.get(corners[1]) == 80:
    distances_from_B = bfs(corners[2], paths)
else:
    distances_from_B = bfs(corners[1], paths)
for light in distances_from_A:
    coordinates[light] = get_xy(distances_from_A, distances_from_B, light)

#now we need to test swapping and rotating so that the coordinates line up.
for swap in (False, True):
    for signx in (1, -1):
        for signy in (1, -1):
            oriented = {}
            for light, (x, y) in coordinates.items():
                if swap:
                    x, y = y, x
                oriented[light] = (signx * x, signy * y)
            shift_x = 47 - oriented["1"][0]
            shift_y = 30 - oriented["1"][1]
            positioned = {}
            for light, (x,y) in oriented.items():
                positioned[light] = (x + shift_x, y + shift_y)
            if check(positioned):
                print(positioned.get("2026"))
#47,30 - 1
#29, 59 - 2
#56, 35 - 3

#Check documentation for explanation