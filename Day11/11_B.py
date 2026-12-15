with open("input.txt", "r") as file:
    data = file.read().strip().split("\n")

possible = {(2026,2026)}



def compute(equation, interval):
    low, high = interval

    if equation[3] == "+":
        amount = int(equation[4])
        return low - amount, high - amount
    else:
        amount = int(equation[2])
        return amount - high, amount - low

def keep_below(equation, func_condition, interval):
    low, high = compute(equation, interval)
    if func_condition is not None:
        limit = int(func_condition[2])
        if func_condition[1] == "<":
            high = min(high, limit - 1)
        else:
            low = max(low, limit + 1)
    if low <= high:
        return low, high
    return None

def keep_above(func_condition, interval):
    low, high = interval
    if func_condition is None:
        return None
    limit = int(func_condition[2])
    if func_condition[1] == "<":
        low = max(low, limit)
    else:
        high = min(high, limit)
    if low <= high:
        return low, high
    return None

def merge(first_interval, second_interval):
    if first_interval is None:
        return [second_interval] if second_interval is not None else []
    if second_interval is None:
        return [first_interval]
    if first_interval[0] > second_interval[0]:
        first_interval, second_interval = second_interval, first_interval
    firstlow, firsthigh = first_interval
    secondlow, secondhigh = second_interval
    if firsthigh >= secondlow - 1:
        return [(firstlow,max(firsthigh, secondhigh))]
    return [first_interval, second_interval]

for i in reversed(data):
    parts = i.split("if")
    instruction = parts[0].split()
    condition = parts[1].split() if len(parts) == 2 else None
    new_possible = set()

    for interval in possible:
        conditioned = keep_below(instruction, condition, interval)
        unchanged = keep_above(condition, interval)

        merged = merge(conditioned, unchanged)
        new_possible.update(merged)

    possible = new_possible

print(possible)

merged = []

for low, high in sorted(possible):
    if merged and low <= merged[-1][1] + 1:
        previous_low, previous_high = merged[-1]
        merged[-1] = (previous_low, max(previous_high, high))
    else:
        merged.append((low, high))

total = sum(high - low + 1 for low, high in merged)
print(total)

#funguje to nevěřim svým očím
#nejvíc otravná ulhoa co jsem dělal, konečně je to over
#musim se učit na fyziku a místo toho dělam ts

#addition -> subtract the number from both the intervals, keep order
#subtraction -> swap the numbers in the intervals, and then subtract both the intervals from the number
#for a condition -> we run only on inputs in interval below the threshold
#then we keep only numbers that don't fit the interval, and then we run the same function on the numbers that fit the interval
#Merging intervals -> (440-459), (460-480) -> (440-480)

#Delší vysvětlení není potřeba, řádek 89-93 popisuje jak celý kód probíhá.