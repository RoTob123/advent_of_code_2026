# NOTE: this solution is outdated. after learning about BFS i decided to reconstruct this solution fully
# this solves part 1 but not part 2 due to wrong positions

import itertools
import matplotlib.pyplot as plt
import numpy as np
import matplotlib as mpl

with open("../inputs/input6") as f:
    # opening data and splitting by newline
    data = f.read().split("\n")

# approach:
# 1. scan all connections and since they aren't directional, copy X-Y to Y as Y-X
connections = {}
for d in data:
    first = int(d.split("-")[0])
    numbers = list(map(int, d.split("-")[1].split(",")))
    for num in numbers:
        if num in connections.keys():
            connections[num].append(first)
    connections[first] = numbers

complete = False # repeat until all passed without adding new connections
while not complete:
    complete = True
    c = connections.copy() # since it crashes because of dict changing during iteration, i copy it a temp variable
    for i in c.items(): # for every connection
        for j in i[1]:
            if j not in connections: # if any node does not have its own key, create one
                connections[j] = [i[0]]
                complete = False
            elif i[0] not in connections[j]: # if it exists, but there's no number found, append it
                connections[j].append(i[0])
                complete = False

true_positions = [(47, 30), (29, 59), (56, 35)] # the actual positions for IDs 1, 2, 3
#true_positions = [(11, 20), (10, 22), (12, 20)] # the actual positions for IDs 1, 2, 3
min_x = min(true_positions, key=lambda x: x[0])[0]
min_y = min(true_positions, key=lambda x: x[1])[1]
true_unpositioned = [(47-min_x, 30-min_y), (29-min_x, 59-min_y), (56-min_x, 35-min_y)] # positions with top-left being 0,0
#true_unpositioned = [(11-min_x, 20-min_y), (10-min_x, 22-min_y), (12-min_x, 20-min_y)] # positions with top-left being 0,0
print(true_unpositioned)
corners = []
net = []
depth = 0

def search_edges(from_point: int, path_num: int):
    # a recursive function that check for edges
    for i in connections[from_point]: # look for edges around current node
        if len(connections[i]) == 3 and i not in path[path_num]: # if it's edge (aka 3 connections) and it's not in path list
            # add that edge to edge list
            path[path_num].append(i)
            search_edges(i, path_num) # start a new round, with "current node" becoming the node found

# my attempt at node searching alg for WIP code
def search_corner(corners_coords: list[int], net: list):
    # this is the second time i've ever coded pathfinding algorithm (first is in 10.py)
    # this one is breadth first search, the map is not very complex to use complex algorithms
    pos = corners_coords.copy()
    open_nodes = [pos]
    came_from = {f"{pos[0]},{pos[1]}": None}
    while len(open_nodes) > 0:
        current = open_nodes.pop()
        if net[current[1]][current[0]] in corners[-2]: # if current node is a previous corner, then we found it!!
            return True
        for neighbour in ([current[0] - 1, current[1]], [current[0] + 1, current[1]], [current[0], current[1] - 1],
                          [current[0], current[1] + 1]):
            if abs(pos[1]-neighbour[1]) < 2 and abs(pos[0]-neighbour[0]) < 2 and net[neighbour[1]][neighbour[0]] != 0 and f"{neighbour[0]},{neighbour[1]}" not in came_from.keys():
                open_nodes.append(neighbour)
                came_from[f"{neighbour[0]},{neighbour[1]}"] = current
    return False

while True:
    # 2. grab any corner node (it always has 2 adjacent nodes) and search all edge nodes at the sides of corner node
    path = [0, [], [], 0, [], [], 0, 0] # the start node, edges of first direction, edges of second direction
    for c in connections.items():
        if len(c[1]) == 2: # if it's corner, start search
            path[0] = c[0] # put its id to idx 0
            path[1].append(c[1][0]) # put 2 adjacent nodes in idx 1, 2
            path[2].append(c[1][1])
            break

    search_edges(path[1][-1], 1)
    search_edges(path[2][-1], 2)

    # 3. grab the opposite of chosen corner node and do the same
    for c in connections.items():
        if len(c[1]) == 2: # if it's corner, start search
            allowed = True
            for i in c[1]:
                if i in path[1] or i in path[2]: # if it's in path (somehow :/), do not allow it
                    allowed = False
                    break
            if allowed:
                path[3] = c[0] # put its id to idx 3
                path[4].append(c[1][0]) # put 2 adjacent nodes in idx 4, 5
                path[5].append(c[1][1])
                break

    # 4. grab 2 left corner nodes
    for c in connections.items():
        if len(c[1]) == 2:
            if c[0] not in (path[0], path[3]):
                path[6] = c[0]
                break
    for c in connections.items():
        if len(c[1]) == 2:
            if c[0] not in (path[0], path[3], path[6]):
                path[7] = c[0]
                break

    # search for edges
    search_edges(path[4][-1], 4)
    search_edges(path[5][-1], 5)

    # this is maybe the junkiest code i've ever written
    # 5. we construct the net for 6.2 and for visualizing
    if depth == 0:
        # create y=0
        net.append([])
        net[-1].append(path[0]) # add the first found corner to it [x]
        for i in path[1]: # fill all except one with edges [xABC]
            net[-1].append(i)
        corners.append([path[0]]) # add that corner to "corners" list
        # basically we check which corner is adjacent to last element of path[1], it can be either path[6] or path[7] (silence)
        edge_used = 0 # which edge id was used
        corner_opp = 0 # which corner is opposite to found corner
        if path[1][-1] in connections[path[6]]:
            net[-1].append(path[6]) # [xABCz]
            corners[-1].append(path[6])
            edge_used = path[1][-1]
            corner_opp = 7
        else:
            net[-1].append(path[7]) # [xABCz]
            corners[-1].append(path[7])
            edge_used = path[1][-1]
            corner_opp = 6
        # this gets the second path of found corner
        point = connections[corners[-1][-1]][1^connections[corners[-1][-1]].index(edge_used)]
        # which path (4 or 5) to add
        path_to_use = 0
        for i in (4, 5):
            try:
                # basically if point above is in path it will not crash
                path[i].index(point)
                path_to_use = i
                break
            except ValueError:
                pass
        # draw path num.2
        for i in path[path_to_use]:
            net.append([]) # add new lines (one last required) [xABCz; ; ; ]
            for j in range(len(path[path_to_use])+1):
                net[-1].append(0) # fill all except last with zeroes [xABCz; 0000; 0000; 0000]
            net[-1].append(i) # add path to last one [xABCz; 0000D; 0000E; 0000F]
        net.append([]) # add last line [xABCz; 0000D; 0000E; 0000F; ]
        for j in range(len(path[path_to_use]) + 1): # and fill it with 0 till last [xABCz; 0000D; 0000E; 0000F; 0000]
            net[-1].append(0)
        net[-1].append(path[3]) # add corner to it [xABCz; 0000D; 0000E; 0000F; 0000w]
        corners[-1].append(path[3])
        for i in range(len(path[path_to_use]), 0, -1): # fill the bottom line with edges [xABCz; 0000D; 0000E; 0000F; 0IHGw]
            net[-1][i] = path[9 - path_to_use][i-1]
        net[-1][0] = path[corner_opp] # add corner [xABCz; 0000D; 0000E; 0000F; yIHGw]
        for i in range(len(path[2]), 0, -1): # add path [xABCz; L000D; K000E; J000F; yIHGw]
            net[i][0] = path[2][i-1]
        corners[-1].append(path[corner_opp])
        # 1st layer done!
    else:
        # for the 2nd+ layer, the instructions for corners are totally different
        # (since we've already done the orientation)
        corners.append([0, 0, 0, 0])
        # permutations because for some reason the rotation matters
        for ptr in itertools.permutations((path[0], path[3], path[6], path[7])):
            corners[-1] = [0, 0, 0, 0]
            for p in ptr:
                for c in ((0, 0, 0), (1, 1, 0), (2, 1, 1), (3, 0, 1)): # (corner_id, pos_x, pos_y)
                    # see search_corner
                    if corners[-1][c[0]] == 0 and search_corner([depth if c[1] == 0 else len(net[0])-depth-1, depth if c[2] == 0 else len(net)-1-depth], net):
                        corners[-1][corners[-2].index(corners[-2][c[0]])] = p
                        break
            # if the opposite corners are at 0 and 2 idxs and no zeroes are in corners[-1], pass!
            if ((path[0] == corners[-1][0] and path[3] == corners[-1][2]) or (path[3] == corners[-1][0] and path[0] == corners[-1][2])) and 0 not in corners[-1]:
                break

        # this is pretty much the same, except no appending
        net[depth][depth] = corners[-1][0]
        for i, n in enumerate(path[1]):
            net[depth][depth+i+1] = n
        edge_used = 0
        corner_opp = 0

        if path[1][-1] in connections[corners[-1][1]]:
            net[depth][-1-depth] = corners[-1][1]
            edge_used = path[1][-1]
            corner_opp = 3
        else:
            net[depth][-1-depth] = corners[-1][3]
            edge_used = path[1][-1]
            corner_opp = 1
        point = connections[corners[-1][4 - corner_opp]][1 ^ connections[corners[-1][4 - corner_opp]].index(edge_used)]
        path_to_use = 0
        for i in (4, 5):
            try:
                path[i].index(point)
                path_to_use = i
                break
            except ValueError:
                pass
        for i, n in enumerate(path[path_to_use]):
            net[depth+i+1][-1-depth] = n
        net[-1-depth][depth] = corners[-1][1]
        for i in range(len(path[path_to_use]), 0, -1):
            net[-1-depth][-1-depth-i] = path[9 - path_to_use][i - 1]
        net[-1-depth][-1-depth] = corners[-1][2]
        net[-1-depth][depth] = corners[-1][3]
        for i in range(len(path[2]), 0, -1):
            net[depth+i][depth] = path[2][i - 1]

    # 6. now, if it's a >3x3 square, cut all corners and edges and start again, and if it IS a 3x3 square, the left
    # node is center
    finish = False
    depth += 1
    if len(connections.keys()) == 9: # 3x3 = 9
        for i in connections.keys():
            if i not in (path[0], path[3], path[6], path[7]) and i not in path[1] and i not in path[2] and i not in path[4] and i not in path[5]: # if it's not corner nor edge, it's center
                print(f"5.1. Center ID: {i}")
                net[depth][depth] = i
                finish = True # flagging that we found center!
                break
    else:
        # in other case, cut all corners and edges and start a new round
        for i in range(4):
            c = connections.copy()
            for delete_id in c.items():
                if delete_id[0] in (path[0], path[3], path[6], path[7]) or delete_id[0] in path[1] or delete_id[0] in path[2] or delete_id[0] in path[4] or delete_id[0] in path[5]: # if it's corner or edge, delete it
                    values = connections.pop(delete_id[0])
                    for k in c.items(): # and also delete all instances inside connections
                        for b in k[1]:
                            if b == delete_id[0]:
                                k[1].remove(b)
    if finish: break

# now, with all the positions of ids, we can finally do the 6.2 part

net_rotated = net.copy()

colors = mpl.colormaps["Spectral"](np.linspace(0, 1, 2027))
colors[0] = np.array([1, 0, 0, 1])
colors[1] = np.array([0, 1, 0, 1])
colors[2] = np.array([0, 0, 1, 1])
colors[2026] = np.array([1, 1, 1, 1])
cmap = mpl.colors.ListedColormap(colors)

fig, (ax, bx) = plt.subplots(2, 1)
ima = ax.imshow(net, cmap=cmap)
ax.set_title("The Net, rotated wrong")
for y in range(len(net)):
    for x in range(len(net[1])):
        if net[y][x] in (1, 2, 3, 2026):
            text = ax.text(x, y, net[y][x], ha="center", va="center", color="black")

for fx in (False, True):
    for fy in (False, True):
        for i in range(4):
            net_rotated = list(zip(*reversed(net_rotated)))
            if fx: net_rotated = net_rotated[::-1]
            if fy: net_rotated = [row[::-1] for row in net_rotated]
            positions = []
            for number in (1, 2, 3, 2026):
                for ynum, y in enumerate(net_rotated):
                    try:
                        positions.append([y.index(number), ynum])
                    except ValueError:
                        continue
            closest_x_dist = true_positions[0][0] - positions[0][0]
            closest_y_dist = true_positions[0][1] - positions[0][1]
            flagged = False
            for p in range(4):
                positions[p][0] += closest_x_dist
                positions[p][1] += closest_y_dist
                if p in (0, 1, 2):
                    if positions[p][0] != true_positions[p][0] or positions[p][1] != true_positions[p][1]:
                        flagged = True
                        break
            if flagged: continue
            imb = bx.imshow(net_rotated, cmap=cmap)
            cbarb = fig.colorbar(imb)
            bx.set_title("The Net, rotated correctly")
            for y in range(len(net_rotated)):
                for x in range(len(net_rotated[1])):
                    if net_rotated[y][x] in (1, 2, 3, 2026):
                        text = bx.text(x, y, net_rotated[y][x], ha="center", va="center", color="black")
            break
        else:
            continue
        break
    else:
        continue
    break

cbara = fig.colorbar(ima)
plt.show()