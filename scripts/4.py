# 4.1. several barcodes

with open("../inputs/input4") as f:
    # split by newlines
    data = f.read().split("\n")

result = 0 # the number that holds answer
for barcode in data: # for each barcode
    if len(barcode.replace("?", "")) in (0, 1): # if it consists of either all "?"'s or one symbol, return 1 (put any letter / letter that's present)
        result += 1
    else:
        bc = barcode # idk why, i think iter is read-only
        size = 1 # size of 1 chunk
        while True: # check until found / size is equal to length of barcode
            broken = False # whether the cycle below was terminated because of false condition
            temp_let = list(bc) # convert to list (str does not support item assignment :/)
            for i, letter in enumerate(bc): # enumerate!!
                if i >= size and letter != "?": # check only if index is outside size and letter is not "?"
                    if temp_let[i%size] in ("?", letter): # if the letter at "i % size" is "?" or is letter, write letter here
                        temp_let[i%size] = letter
                    else:
                        broken = True # terminated since 2 letters overlap
                        break
            if not broken: # if the whole barcode is unterminated, add size to result!
                result += size
                break
            size += 1 # increment size otherwise
            if size >= len(bc): # and if it's more than length of barcode, add it too
                result += size
                break

print(f"4.1. Sum of several barcodes: {result}")

# 4.2. one long barcode
# it's literally the same, just it's huge one

with open("../inputs/input4") as f:
    data = f.read().replace("\n", "")

result = 0 # the number that holds answer
if len(data.replace("?", "")) in (0, 1): # if it consists of either all "?"'s or one symbol, return 1 (put any letter / letter that's present)
    result += 1
else:
    bc = data # idk why, i think iter is read-only
    size = 1 # size of 1 chunk
    while True: # check until found / size is equal to length of barcode
        broken = False # whether the cycle below was terminated because of false condition
        temp_let = list(bc) # convert to list (str does not support item assignment :/)
        for i, letter in enumerate(bc): # enumerate!!
            if i >= size and letter != "?": # check only if index is outside size and letter is not "?"
                if temp_let[i%size] in ("?", letter): # if the letter at "i % size" is "?" or is letter, write letter here
                    temp_let[i%size] = letter
                else:
                    broken = True # terminated since 2 letters overlap
                    break
        if not broken: # if the whole barcode is unterminated, add size to result!
            result += size
            break
        size += 1 # increment size otherwise
        if size >= len(bc): # and if it's more than length of barcode, add it too
            result += size
            break

print(f"4.2. Fewest instructions for huge barcode: {result}")