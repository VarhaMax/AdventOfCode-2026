with open("input.txt", "r") as file:
    data = file.read().splitlines()

sum = 0

def get_instructions(barcode):
    for try_len in range(1, len(barcode) + 1):
        list_bar = list(barcode)

        for i in range(len(list_bar) - try_len):
            if list_bar[i] == "?":
                list_bar[i] = list_bar[i + try_len]
            elif list_bar[i + try_len] == "?":
                list_bar[i + try_len] = list_bar[i]
            elif list_bar[i] != list_bar[i + try_len]:
                break
        else:
            return try_len

for barcode in data:
    sum += get_instructions(barcode)

print(sum)

#???bgb??r -> bgbbbr -> bbrbgbbbr #SOLUTION FOR WHEN YOU HAVE 2 BLOCKS OF LETTER(S) AND A BLANK IN BETWEEN
#o??v???y -> ovyvo -> ovyvoovy
#b??????r -> br
#b???????r -> bbrbbrbbr
#??? y??o ? -> oy
#??rr?yyr -> rrryyr -> yrrrryyr
#r??y??o? -> rroy -> rroyrroy
#?y?o???o -> oyoo