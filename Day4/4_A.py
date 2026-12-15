with open("input.txt", "r") as file:
    data = file.read().splitlines()

sum = 0

#Způsob kterým jsem toto vyřešil je že zkouším různé délky vzoru, a hledám vždy jestli v této délce jsou nějaké 2 písmena v nesouladu.

def get_instructions(barcode):
    for try_len in range(1, len(barcode) + 1):
        list_bar = list(barcode)

        for i in range(len(list_bar) - try_len):
            if list_bar[i] == "?":
                list_bar[i] = list_bar[i + try_len] #kdybychom měli pattern r????b a zkoušeli délku 3 tak by prošel první check i druhý check ikdyž prostřední ? musí být jiné písmeno, proto ho nastavím jako písmeno aby se tohle nstalo
            elif list_bar[i + try_len] == "?":
                list_bar[i + try_len] = list_bar[i]
            elif list_bar[i] != list_bar[i + try_len]:
                break
        else:
            return try_len

for barcode in data:
    sum += get_instructions(barcode)

print(sum)

# Meaningless notes down below
#???bgb??r -> bgbbbr -> bbrbgbbbr #SOLUTION FOR WHEN YOU HAVE 2 BLOCKS OF LETTER(S) AND A BLANK IN BETWEEN
#o??v???y -> ovyvo -> ovyvoovy
#b??????r -> br
#b???????r -> bbrbbrbbr
#??? y??o ? -> oy
#??rr?yyr -> rrryyr -> yrrrryyr
#r??y??o? -> rroy -> rroyrroy
#?y?o???o -> oyoo