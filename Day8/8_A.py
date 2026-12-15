with open("input.txt", "r") as file:
    data = file.read().splitlines()
print(data)
password = data[0].split(" ", 1)[1]
start = int(data[1].split(" ", 2)[2])
length = int(data[2].split(" ", 2)[2])
step = 1
def print_seed(iteration, pass_string):
    tb_reversed = pass_string[iteration-1:2*iteration - 1]
    tb_reversed = tb_reversed[::-1]
    pass_string += tb_reversed
    return pass_string
while(len(password) < int(start) + int(length)):
    password = print_seed(step, password)
    step += 1
print(password[start-1:start-1+length])

#V podstatě přesně použiju instrukce ze zadání, hodně jsem se naučil o slicingu skrz tuto úlohu.