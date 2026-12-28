import itertools
from queue import Queue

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
#true_positions = [(47, 30), (29, 59), (56, 35)] # the actual positions for IDs 1, 2, 3 (for actual task)
true_positions = [(11, 20), (10, 22), (12, 20)] # the actual positions for IDs 1, 2, 3 (for example)
min_x = min(true_positions, key=lambda x: x[0])[0]
min_y = min(true_positions, key=lambda x: x[1])[1]
#true_unpositioned = [(47-min_x, 30-min_y), (29-min_x, 59-min_y), (56-min_x, 35-min_y)] # positions with top-left being 0,0 (for actual task)
true_unpositioned = [(11-min_x, 20-min_y), (10-min_x, 22-min_y), (12-min_x, 20-min_y)] # positions with top-left being 0,0 (for example)

depth = 0
size = 2

# this is the third time i've ever coded pathfinding algorithm (first is in 10.py, second in 8 (old).py)
# this one is breadth first search, the map is not very complex to use complex algorithms
# corner search (from first)
def bfs(start: int, conns: dict, goal: list[int]):
    open_nodes = Queue()
    open_nodes.put(start)
    came_from = {start: None}
    while not open_nodes.empty():
        current = open_nodes.get()
        if current in goal:
            backtrack = current
            path = []
            while backtrack != start:
                path.append(backtrack)
                backtrack = came_from[backtrack]
            return path[::-1], came_from

        for neighbour in conns[current]:
            if len(conns[neighbour]) in (2, 3) and neighbour not in came_from.keys():
                open_nodes.put_nowait(neighbour)
                came_from[neighbour] = current
    backtrack = goal[0]
    path = []
    while backtrack != start:
        path.append(backtrack)
        backtrack = came_from[backtrack]
    return path[::-1], came_from

# 2. find any corner (it has only 2 adjacent nodes)
corners = [[]]
paths_found = []
begin_node = 0
for c in connections.items():
    if len(c[1]) == 2:  # if it's corner,
        begin_node = c[0]  # put its id to starting node
        break
for c in connections.items():  # round 2
    if len(c[1]) == 2:  # if it's corner,
        corners[-1].append(c[0])  # add it to corners

cs = corners[-1].copy() # create an array of corners
cs.remove(begin_node) # and remove the one from which we begin

path_to_corner = bfs(begin_node, connections, cs) # find the closest corner, it can be at 0;n or n;0, but not at n;n
paths_found.append(path_to_corner[0]) # add it to found paths

size += len(path_to_corner[0]) - 1 # path - reached corner = amount of edges
net = np.zeros((size, size)) # create net (i even did it with numpy bru)

net[0][0] = begin_node # 0;0 = the corner we started from [ x0000; 00000; 00000; 00000; 00000 ]
for i, n in enumerate(path_to_corner[0]): # copy edges + corner to net [ xABCy; 00000; 00000; 00000; 00000 ]
    net[0][i + 1] = n
for i in range(2):
    last_node = path_to_corner[0][-1]  # it starts at corner and since it's reversed, it's at end
    cs.remove(last_node) # remove the corner we started previously
    path_to_corner = bfs(last_node, connections, cs) # find and add to found paths
    paths_found.append(path_to_corner[0])
    if i == 0:
        for i, n in enumerate(path_to_corner[0]): # if it's first iteration, copy it to n;y [ xABCy; 0000D; 0000E; 0000F; 0000z ]
            net[i + 1][-1] = n
    else:
        for i, n in enumerate(path_to_corner[0]): # else copy it to x;n [ xABCy; 0000D; 0000E; 0000F; wIHGz ]
            net[-1][size - 2 - i] = n
last_node = path_to_corner[0][-1]
path_to_corner = bfs(last_node, connections, [begin_node]) # find the corner we began from
paths_found.append(path_to_corner[0])
for i, n in enumerate(path_to_corner[0]): # and copy the rest of edges [ xABCy; L000D; K000E; J000F; wIHGz ]
    net[size - 2 - i][0] = n

# cut all corners and edges and start a new round
prev_conns = {}
for i in connections.items():
    prev_conns[i[0]] = i[1].copy()
for delete_id in prev_conns.keys():
    for path in paths_found:  # if it's edge or corner (in all paths, there's one corner), delete it
        if delete_id in path or delete_id in corners[-1]:
            values = connections.pop(delete_id)
            for k in values:  # and also delete all instances inside connections
                connections[k].remove(delete_id)
            break

depth = 1
while depth < size // 2:
    # 2. find oriented corners (it has a corner 2 steps away from it)
    corners.append([0, 0, 0, 0])
    paths_found = []
    for c in connections.items():
        if len(c[1]) == 2:  # if it's corner,
            for i, n in enumerate(corners[-2]): # find one of corners
                if len(bfs(c[0], prev_conns, [n])[0]) == 2:
                    corners[-1][i] = c[0] # and if it did, add to new corners array
                    break
    begin_node = corners[-1][0] # we begin from 0th corner

    for i in range(4):
        # sometimes indexes 2 and 3 switch places, thus returning longer path
        # if it happens, switch them back
        if i == 1 and len(bfs(corners[-1][i], connections, [corners[-1][(i+1)%4]])[0]) > size-depth*2:
            temp = corners[-1][2]
            corners[-1][2] = corners[-1][3]
            corners[-1][3] = temp
        # the other logic is the same
        path_to_corner = bfs(corners[-1][i], connections, [corners[-1][(i+1)%4]])
        paths_found.append(path_to_corner[0])
        match i:
            case 0:
                for i, n in enumerate(path_to_corner[0]):
                    net[depth][depth + i + 1] = n
            case 1:
                for i, n in enumerate(path_to_corner[0]):
                    net[depth + i + 1][size-1-depth] = n
            case 2:
                for i, n in enumerate(path_to_corner[0]):
                    net[size-1-depth][size-2-depth-i] = n
            case 3:
                for i, n in enumerate(path_to_corner[0]):
                    net[size - 2 - depth - i][depth] = n


    # cut all corners and edges and start a new round
    prev_conns = {}
    for i in connections.items():
        prev_conns[i[0]] = i[1].copy()
    for delete_id in prev_conns.keys():
        for path in paths_found:  # if it's edge or corner (in all paths, there's one corner), delete it
            if delete_id in path or delete_id in corners[-1]:
                values = connections.pop(delete_id)
                for k in values:  # and also delete all instances inside connections
                    connections[k].remove(delete_id)
                break
    depth += 1

net[depth][depth] = list(connections.keys())[0]
print(f"6.1. Center's ID: {int(net[depth][depth])}")

# now, with all the positions of ids, we can finally do the 6.2 part

net_rotated = net.copy() # copy actual net

# create a nice colormap to highlight IDs 1, 2, 3, 7 (or 2026)
colors = mpl.colormaps["Spectral"](np.linspace(0, 1, 10))#2027)) # for actual input
colors[0] = np.array([1, 0, 0, 1])
colors[1] = np.array([0, 1, 0, 1])
colors[2] = np.array([0, 0, 1, 1])
colors[7] = np.array([1, 1, 1, 1]) # for example
# colors[2026] = np.array([1, 1, 1, 1]) # for actual input
cmap = mpl.colors.ListedColormap(colors)

# create 1/2 subplots, where the net is rotated wrong
fig, (ax, bx) = plt.subplots(2, 1)
ima = ax.imshow(net, cmap=cmap)
ax.set_title("The Net, rotated wrong")
for y in range(len(net)):
    for x in range(len(net[1])):
        if net[y][x] in (1, 2, 3, net[depth][depth], 7): #2026): (for actual input)
            text = ax.text(x, y, int(net[y][x]), ha="center", va="center", color="black")
ax.set_xticks(np.arange(0, size-1+.1, 1))
ax.set_yticks(np.arange(0, size-1+.1, 1))

answers = []

drew = False
for fx in (False, True):
    for fy in (False, True):
        for i in range(4):
            # rotate the net (thanks to paldepind on stack overflow)
            net_rotated = list(zip(*reversed(net)))
            # do it 0/1/2/3 times to rotate to 90/180/270/0 degrees
            for j in range(i):
                net_rotated = list(zip(*reversed(net_rotated)))
            # generate flipped array (because slicing doesn't work for some reason)
            result = []
            for y in range(size):
                result.append([])
                for x in range(size):
                    result[-1].append(net_rotated[y if not fy else size - 1 - y][x if not fx else size - 1 - x])
            net_rotated = result.copy() # copy the flipped array to rotated
            positions = [] # find all required IDs
            for number in (1, 2, 3, 7): #2026): (for actual input)
                for ynum, y in enumerate(net_rotated):
                    try:
                        positions.append([y.index(number), ynum])
                    except ValueError:
                        continue
            # find all positions close to 0 (aka min)
            min_x_f = min(positions, key=lambda l: l[0])[0]
            min_y_f = min(positions, key=lambda l: l[1])[1]
            flagged = False
            for p in range(4):
                positions[p][0] -= min_x_f # add the values above
                positions[p][1] -= min_y_f
                if p in (0, 1, 2):
                    if positions[p][0] != true_unpositioned[p][0] or positions[p][1] != true_unpositioned[p][1]: # if any of there three positions are not positioned right, we may not continue
                        flagged = True
                        break

            if not flagged: # if the number was not flagged, add it to answers!!!!
                x_off = true_positions[0][0] - positions[0][0]
                y_off = true_positions[0][1] - positions[0][1]
                answers.append((positions[-1][0] + x_off, positions[-1][1] + y_off))
            if not flagged and not drew: # if it was not drawn too, draw it
                drew = True
                imb = bx.imshow(result, cmap=cmap)
                cbarb = fig.colorbar(imb)
                bx.set_title("The Net, rotated correctly (one of answers)")
                for y in range(len(net_rotated)):
                    for x in range(len(net_rotated[1])):
                        if result[y][x] in (1, 2, 3, net[depth][depth], 7): #2026): (for actual input)
                            text = bx.text(x, y, int(result[y][x]), ha="center", va="center", color="black")
                bx.set_xticks(np.arange(0, size - 1 + .1, 1))
                bx.set_yticks(np.arange(0, size - 1 + .1, 1))
        else:
            continue
    else:
        continue
    break

# finally, there you go. gg
print(f"6.2. Found positions of \"2026\" (or \"7\") light: {answers}")
cbara = fig.colorbar(ima)
plt.show()