map = []
found_corner_l = ()
found_corner_r = ()
sum = 0

def find_square(l_corner: tuple, r_corner: tuple, map: list) -> bool:
    dr = r_corner[0] - l_corner[0]
    dc = r_corner[1] - l_corner[1]
    pos_check1 = (dc, dr * -1)
    if not (0 <= l_corner[0] + pos_check1[0] < len(map)) or not (0 <= l_corner[1] + pos_check1[1] < len(map[0])):
        return False
    if not (0 <= r_corner[0] + pos_check1[0] < len(map)) or not (0 <= r_corner[1] + pos_check1[1] < len(map[0])):
        return False
    if map[pos_check1[0] + l_corner[0]][pos_check1[1] + l_corner[1]] != "#":
        return False
    if map[pos_check1[0] + r_corner[0]][pos_check1[1] + r_corner[1]] != "#":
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
        found_corner_r = ()
        found_corner_l = ()
        if map[row][col] == "#":
            found_corner_l = (row, col)
            for row2 in range(row, len(map)):
                for col2 in range(col + 1, len(map[row2])):
                    if map[row2][col2] == "#":
                        found_corner_r = (row2, col2)
                        if find_square(found_corner_l, found_corner_r, map):
                            sum += 1
                        else:
                            found_corner_r = ()

print(sum)

#Check documentation for explanation
