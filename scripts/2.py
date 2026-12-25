# lookup string to convert colors to numbers
lookup = "roygbv"

with open("../inputs/input2") as f:
    data = list(f.read()) # split the data to color letters

data = [ lookup.find(x) for x in data ] # convert to numbers
point = 0 # position of robot

for pointer in range(len(data)): # scan whole data
    if ((point%6) - data[pointer]) % 6 == 0: # if current color is equal to color at index (i.e. if difference between them is zero)
        point += 6 # increment by 6
    else:
        point += (data[pointer] - (point%6)) % 6 # else just increment by that (comment above) difference

# print the position (2.1 done)
print(f"2.1. Raw distance travelled: {point} (finished at \"{lookup[point%6]}\")")

# since task's text says that elves picked the farthest point from current one, you can just sort in reverse
# we start at red, so all zeroes (aka red) will be the farthest points from start
# convert zeroes to 6
data = [ 6 if x == 0 else x for x in data ]
# sort in reverse
data.sort(reverse=True)
# modulus because i want so, maybe it's faster than condition
data = [ x%6 for x in data ]

# read code above
point = 0
for pointer in range(len(data)):
    if ((point%6) - data[pointer]) % 6 == 0:
        point += 6
    else:
        point += (data[pointer] - (point%6)) % 6

# print position (2.2 done)
print(f"2.2. Optimized distance travelled: {point} (finished at \"{lookup[point%6]}\")")