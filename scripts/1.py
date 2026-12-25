with open("../inputs/input1") as f:
    # opening input and converting to ints
    data = list(map(int, f.read().split("\n")))

# creating a dict that contains number of appearances of id
appearance = {}
# filling data, if the id is not in dict, create a key with item int(1), else add 1 to existing entry
for i in data:
    if i not in appearance.keys():
        appearance[i] = 1
    else:
        appearance[i] += 1

# converting to list out of tuples (id, appearances)
items = list(appearance.items())
# sorting them by item, in reverse
items.sort(key=lambda x: x[1], reverse=True)
# printing result 1.1
print(f"1.1. Three most common multiplied: {items[0][0]*items[1][0]*items[2][0]} ({items[0]}, {items[1]}, {items[2]})")
# reversing items, since sorting is already done
items = items[::-1]
# printing result 1.2
print(f"1.2. Three least common multiplied: {items[0][0]*items[1][0]*items[2][0]} ({items[0]}, {items[1]}, {items[2]})")