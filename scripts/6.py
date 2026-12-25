import math

import itertools
import matplotlib.pyplot as plt

with open("../actual_inputs/input6") as f:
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

positions_of_required_nodes = [[0, 0], [0, 0], [0, 0], [0, 0]] # IDs of 1, 2, 3, 2026 accordingly
true_positions = [(47, 30), (29, 59), (56, 35)] # the actual positions for IDs 1, 2, 3
corners = []
net = []
depth = 0

def search_edges(from_point: int, path_num: int):
    # a recursive function that check for edges
    for i in connections[from_point]: # look for edges around current node
        if len(connections[i]) == 3 and i not in path[path_num]: # if it's edge (aka 3 connections) and it's not in path list
            # this is WIP code, do not look unless want your eyes burned /j
            match i:
                case 1: positions_of_required_nodes[0] = [depth+(0 if path_num in (2, 5) else len(path[path_num])), depth+(0 if path_num in (1, 4) else len(path[path_num]))]
                case 2: positions_of_required_nodes[1] = [depth + (0 if path_num in (2, 5) else len(path[path_num])),
                                                     depth + (0 if path_num in (1, 4) else len(path[path_num]))]
                case 3: positions_of_required_nodes[2] = [depth + (0 if path_num in (2, 5) else len(path[path_num])),
                                                     depth + (0 if path_num in (1, 4) else len(path[path_num]))]
                case 2026: positions_of_required_nodes[3] = [depth + (0 if path_num in (2, 5) else len(path[path_num])),
                                                     depth + (0 if path_num in (1, 4) else len(path[path_num]))]
            # add that edge to edge list
            path[path_num].append(i)
            search_edges(i, path_num) # start a new round, with "current node" becoming the node found

# my attempt at node searching alg for WIP code
def search_corner(corner_id: int, depth: int, corners_coords: list[list[int]], net: list):
    if depth == 1:
        c_coords = []
        for xy in ((-1, 0), (1, 0), (0, 1), (0, -1)):
            c_coords.append((corners_coords[0][0] + xy[0], corners_coords[0][1] + xy[1]))
        print(c_coords)
        return search_corner(corner_id, depth+1, c_coords, net)
    else:
        for c in corners_coords:
            for xy in ((-1, 0), (1, 0), (0, 1), (0, -1)):
                if 0 <= c[0] + xy[0] < len(net[0]) and 0 <= c[1] + xy[1] < len(net):
                    if net[c[1] + xy[1]][c[0] + xy[0]] == corner_id:
                        return True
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

    # don't read unless know risks. it's very WIP code that will possibly burn your eyes /j (2)
    if depth == 0:
        net.append([])
        net[-1].append(path[0])
        for i in path[1]:
            net[-1].append(i)
        corners.append([path[0]])
        edge_used = 0
        corner_opp = 0
        if path[1][-1] in connections[path[6]]:
            net[-1].append(path[6])
            corners[-1].append(path[6])
            edge_used = path[1][-1]
            corner_opp = 7
        else:
            net[-1].append(path[7])
            corners[-1].append(path[7])
            edge_used = path[1][-1]
            corner_opp = 6
        point = connections[corners[-1][-1]][1^connections[corners[-1][-1]].index(edge_used)]
        path_to_use = 0
        for i in (4, 5):
            try:
                path[i].index(point)
                path_to_use = i
                break
            except ValueError:
                pass
        for i in path[path_to_use]:
            net.append([])
            for j in range(len(path[path_to_use])+1):
                net[-1].append(0)
            net[-1].append(i)
        net.append([])
        for j in range(len(path[path_to_use]) + 1):
            net[-1].append(0)
        net[-1].append(path[3])
        corners[-1].append(path[3])
        for i in range(len(path[path_to_use]), 0, -1):
            net[-1][i] = path[9 - path_to_use][i-1]
        net[-1][0] = path[corner_opp]
        for i in range(len(path[2]), 0, -1):
            net[i][0] = path[2][i-1]
        corners[-1].append(path[corner_opp])
    else:
        corners.append([0, 0, 0, 0])
        for pts in itertools.permutations((path[0], path[3], path[6], path[7])):
            corners[-1] = [0, 0, 0, 0]
            for p in pts:
                print(p)
                for c in ((0, 0, 0), (1, 1, 0), (2, 1, 1), (3, 0, 1)):
                    if corners[-1][c[0]] == 0 and search_corner(corners[-2][c[0]], 1, [[depth if c[1] == 0 else len(net[0])-depth, depth if c[2] == 0 else len(net)-depth]], net):
                        corners[-1][corners[-2].index(corners[-2][c[0]])] = p
                        break
                print(corners)

    # 5. now, if it's a >3x3 square, cut all corners and edges and start again, and if it IS a 3x3 square, the left
    # node is center
    finish = False
    depth += 1
    if len(connections.keys()) == 9: # 3x3 = 9
        for i in connections.keys():
            if i not in (path[0], path[3], path[6], path[7]) and i not in path[1] and i not in path[2] and i not in path[4] and i not in path[5]: # if it's not corner nor edge, it's center
                print(f"5.1. Center ID: {i}")
                # this is also wip code don't look
                distance = (true_positions[0][0]-positions_of_required_nodes[0][0], true_positions[0][1]-positions_of_required_nodes[0][1])
                for j in positions_of_required_nodes:
                    j[0] += distance[0]
                    j[1] += distance[1]
                net[depth][depth] = i
                # ok you can look now
                finish = True # flagging that we found center!
                break
    else:
        # in other case, cut all centers and edges and start a new round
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

# a bit of matplotlib, still wip but now easily readable
im = plt.imshow(net, cmap="YlGn")
cbar = plt.colorbar(im)
plt.show()