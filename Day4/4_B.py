with open("input.txt", "r") as file:
    data = file.read().replace("\n", "")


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

print(get_instructions(data))
