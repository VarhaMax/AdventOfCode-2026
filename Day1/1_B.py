with open("input.txt", "r") as file:
    data = [int(line.strip()) for line in file]
most_common = {}
for num in data:
    for number in data:
        most_common[number] = most_common.get(number, 0) + 1
biggest_nums = (sorted(most_common, key=most_common.get, reverse=False)[:3])
print(biggest_nums[0] * biggest_nums[1] * biggest_nums[2])