map = []
found_corner_tl = 0
found_corner_tr = 0
sum = 0

def find_square(row: int, tl_corner, tr_corner, map: list) -> bool:
    distance = tr_corner - tl_corner
    if distance + row >= len(map):
        return False
    if map[row + distance][tl_corner] != "#":
        return False
    if map[row + distance][tr_corner] != "#":
        return False
    return True

with open("input.txt", "r") as file:
    data = file.read().splitlines()
    for row in range(len(data)):
        map.append([])
        for col in data[row]:
            map[row].append(col)
for row in range(len(map)):
    for col in range(len(map[row])):
        found_corner_tr = 0
        found_corner_tl = 0
        if map[row][col] == "#":
            found_corner_tl = col
            for col2 in range(found_corner_tl + 1, len(map[row])):
                if map[row][col2] == "#":
                    found_corner_tr = col2
                    distance = found_corner_tr - found_corner_tl
                    if find_square(row, found_corner_tl, found_corner_tr, map):
                        sum += 1
                    else:
                        found_corner_tr = 0


print(sum)