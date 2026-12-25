from itertools import permutations

# reading data, splitting by y-axis
with open("../inputs/input3") as f:
    data = f.read().split("\n")

# splitting by x-axis
data = [ list(x) for x in data ]
count_squares = 0 # the answer
for y in range(len(data)-1):
    for x in range(len(data[y])-1): # minus one because top-left square cannot appear at the bottom and right edge of map
        if data[y][x] == "#": # check if it's a tree
            try: # check until it ValueErrors (due to not finding "#") or IndexErrors (because incorrect index)
                prev_idx = x+1 # since the square are unrotated in part 1, we can just seek through x-axis, this sets from which index to search
                while True:
                    next_idx = data[y].index("#", prev_idx) # searches for next "#", can break if no "#" are found
                    distance = next_idx - x # calculates distance between two points
                    prev_idx = next_idx + 1 # sets from which index to search after that cycle
                    if data[y + distance][x] == "#" and data[y + distance][next_idx] == "#": # if the points below found ones are also #'s, count that as a square, can break if index outside map
                        count_squares += 1
            except ValueError:
                pass
            except IndexError:
                pass

print(f"3.1. Unrotated square count: {count_squares}")

# now we have to include rotated squares (oh no)
# originally, it was computing for 5.5 minutes, however i optimized it to 2 SECONDS. simply by moving the
# "are dots 3 and 4 hashes?" upper, maybe you can see why
count_squares = 0 # answer
used = [] # to avoid searching same squares
for y in range(len(data)-1):
    for x in range(len(data[y])-1):
        if data[y][x] == "#":
                # now i haven't thought of any elegant solution, so this is pure bruteforce
                for y1 in range(y, len(data)):
                    for x1 in range(x, len(data[y1])): # check for all points at right and down from current
                        if (x1 != x or y1 != y) and data[y1][x1] == "#": # if it's not that point and found point is "#"
                            try:
                                dist_x = abs(x1 - x) # calculate distance x
                                dist_y = abs(y1 - y) # calculate distance y
                                x2 = x-dist_y # find coordinates of 2 other points
                                y2 = y+dist_x
                                x3 = x1-dist_y
                                y3 = y1+dist_x
                                flagged = False # that flags if a square is irrelevant
                                # if these 2 points are not #, flag them
                                if data[y2][x2] != "#" or data[y3][x3] != "#":
                                    flagged = True
                                # if x of found points is less than 0 or 2 points overlap
                                elif x2 < 0 or x3 < 0 or (x, y) == (x2, y2) or (x, y) == (x3, y3) or (x1, y1) == (x2, y2) or (x1, y1) == (x3, y3):
                                    flagged = True
                                elif abs(x2 - x3) != dist_x or abs(y2 - y3) != dist_y: # if the distance between 2 points becomes wrong (for some reason)
                                    flagged = True
                                else:
                                    # if these 4 points already appeared at used list, flag them too
                                    for i in permutations(((x, y), (x1, y1), (x2, y2), (x3, y3))):
                                        if i in used:
                                            flagged = True
                                            break
                                # if it was not flagged
                                if not flagged:
                                    used.append(((x, y), (x1, y1), (x2, y2), (x3, y3)))
                                    count_squares += 1
                            except ValueError:
                                pass
                            except IndexError:
                                pass
# there you go.
print(f"3.2. Rotated square count: {count_squares}")