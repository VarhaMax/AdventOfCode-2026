with open("input.txt", "r") as file:
    data = file.read().split("\n")

acc = 2026

for i in range(len(data)):
    data[i] = data[i].split("if")
    if len(data[i]) == 1:
        exec(data[i][0].strip())
    else:
        if eval(data[i][1].strip()) == True:
            exec(data[i][0].strip())
print(acc)

#Udělám si přímo acc variable, a jelikož je input v podstatě jen python code, tak ho můžu rovnou spustit.