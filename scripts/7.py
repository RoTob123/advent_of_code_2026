import matplotlib.pyplot as plt

with open("../inputs/input7") as f:
    # opening data and splitting by newline
    data = f.read().split("\n")

coordinates = {}
while True: # we continue this until all coords are filled or SHOVEL found
    complete = True
    for coord in data:
        tokenized = coord.split(" ")
        if tokenized[2] == "at":
            # I. parsing absolute coordinates
            coords = list(map(int, tokenized[3].split(",")))
            coordinates[tokenized[0]] = (coords[0], coords[1])
        elif tokenized[3] == "from":
            # II. parsing relative coordinates
            # this is as easy as adding/subtracting, but if not found, write it as TBD
            coords = list(map(int, tokenized[2].split(",")))
            try:
                coordinates[tokenized[0]] = (coordinates[tokenized[4]][0]+coords[0], coordinates[tokenized[4]][1]+coords[1])
            except KeyError:
                coordinates[tokenized[0]] = "TBD"
                complete = False
            except TypeError:
                coordinates[tokenized[0]] = "TBD"
                complete = False
        elif tokenized[2] == "between":
            # III. parsing coordinates inbetween
            # found average of 2 numbers, but if not found, write it as TBD
            try:
                coordinates[tokenized[0]] = (int((coordinates[tokenized[3]][0]+coordinates[tokenized[5]][0])/2),
                                             int((coordinates[tokenized[3]][1]+coordinates[tokenized[5]][1])/2))
            except KeyError:
                coordinates[tokenized[0]] = "TBD"
                complete = False
            except TypeError:
                coordinates[tokenized[0]] = "TBD"
                complete = False
    if complete or (coordinates["SHOVEL"] != "TBD"): break
print(f"7.1. Coordinates of a SHOVEL: {coordinates["SHOVEL"][0]},{coordinates["SHOVEL"][1]}")

# uhh... for some reason the code does NOT reach X, it stays as TBD :/
# so i generated one little labeled matplot scatter
a = list(coordinates.items())
a = [i for i in a if i[1] != "TBD"]
a.sort(key=lambda x: x[1][1])
plot_data = {
    "x": [ x[1][0] for x in a ],
    "y": [ x[1][1] for x in a ]
}
plt.scatter("x", "y", data=plot_data)
for i in a:
    plt.text(i[1][0], i[1][1], i[0])
plt.show()