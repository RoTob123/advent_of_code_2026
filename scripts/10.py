with open("../inputs/input10") as f:
    # opening data and splitting by 2 newlines (regions split by 2)
    data = f.read()
    regions_raw = data.split("\n\n")

regions = [ [ list(map(int, y)) for y in x.replace(".", "0").replace("#", "1").replace("@", "0").replace("S", "2").split("\n") ] for x in regions_raw ] # convert to list of symbols
print(regions)

sums_path = []
for region in range(len(regions)):
    sums_path.append(0)
    robots = []
    goals = []
    width = len(regions[region][0])
    height = len(regions[region])
    start_idx = 0
    for j in range(regions_raw[region].count("@")):
        idx = regions_raw[region].replace("\n", "").find("@", start_idx+1)
        start_idx = idx
        robots.append([idx % width, idx // width])
    for j in range(regions_raw[region].count("S")):
        idx = regions_raw[region].replace("\n", "").find("S", start_idx+1)
        start_idx = idx
        goals.append([idx % width, idx // width])

    for robot in range(len(robots)):
        region_to_scan = regions[region].copy()
        pos = robots[robot].copy()
        open_nodes = [pos]
        came_from = { f"{pos[0]},{pos[1]}": None }
        goal_reached = []
        while len(open_nodes) > 0:
            current = open_nodes.pop()
            if current in goals:
                goal_reached = current.copy()
                break
            for neighbour in ([current[0]-1, current[1]], [current[0]+1, current[1]], [current[0], current[1]-1], [current[0], current[1]+1]):
                if region_to_scan[neighbour[1]][neighbour[0]] != 1 and f"{neighbour[0]},{neighbour[1]}" not in came_from.keys():
                    open_nodes.append(neighbour)
                    came_from[f"{neighbour[0]},{neighbour[1]}"] = current
        current = goal_reached
        path = []
        while current != pos:
            path.append(current)
            current = came_from[f"{current[0]},{current[1]}"]
        sums_path[-1] += len(path)

answer1 = sums_path[-1]
for i in range(len(sums_path)-1):
    answer1 *= sums_path[i]
print(f"10.1. Shortest path length, multiplied: {answer1} ({sums_path})")