# this code is fully wip, so look only if you want to give hints or help

# reading data, splitting by y-axis
with open("../inputs/input9") as f:
    data = f.read().replace("F", "┌").replace("7", "┐").replace("L", "└").replace("J", "┘").replace("#", "○")
    print(data)
    data = data.split("\n")

# splitting by x-axis
data = [ list(x) for x in data ]

# deducting as many as possible
x_length = len(data[0])-1
y_length = len(data)-1
corners = ("┌", "┐", "└", "┘")
# put corners in.. uhh.. corners
for pos in ((0, 0, "┌"), (x_length, 0, "┐"), (0, y_length, "└"), (x_length, y_length, "┘")):
    if data[pos[1]][pos[0]] != "○":
        data[pos[1]][pos[0]] = pos[2]

def can_connect(p1: str, p2: str):
    if (p1 == "┌" and p2 == "┐") or (p1 == "└" and p2 == "┘") or (p1 == "┘" and p2 == "┐") or (p1 == "┐" and p2 == "┘")\
       or (p1 == "┐" and p2 == "┌") or (p1 == "┘" and p2 == "└") or (p1 == "┐" and p2 == "┘") or (p1 == "┘" and p2 == "┐"):
        return True
    else: return False

while True:
    for y in range(len(data)):
        for x in range(len(data[y])):
            # x-axis
            if 0 < x < x_length and data[y][x] == ".":
                if (data[y][x-1] == "." or data[y][x - 1] in corners) and data[y][x + 1] == "○":
                    if y == 0:
                        data[y][x] = "┐"
                    else: data[y][x] = "┘"
                elif data[y][x-1] == "○" and (data[y][x+1] == "." or data[y][x + 1] in corners):
                    if y == 0:
                        data[y][x] = "┌"
                    else:
                        data[y][x] = "└"
                elif data[y][x-1] in corners and data[y][x+1] in corners and can_connect(data[y][x-1], data[y][x+1]):
                    data[y][x] = "-"
            # y-axis
            if 0 < y < y_length and data[y][x] == ".":
                if (data[y-1][x] == "." or data[y-1][x] in corners) and data[y+1][x] == "○":
                    if x == 0:
                        data[y][x] = "┐"
                    else: data[y][x] = "┘"
                elif data[y-1][x] == "○" and (data[y+1][x] == "." or data[y+1][x] in corners):
                    if x == 0:
                        data[y][x] = "┌"
                    else:
                        data[y][x] = "┐"
                elif data[y-1][x] in corners and data[y+1][x] in corners and can_connect(data[y-1][x], data[y+1][x]):
                    data[y][x] = "|"

    print()
    for y in range(len(data)):
        for x in range(len(data[y])):
            print(data[y][x], end="")
        print()