# INFINITE RAM REQUIREMENT, I CHOOSE YOU

with open("../inputs/input12") as f:
    # opening data and splitting by 2 newlines
    data_rawest = f.read()
    data_raw = data_rawest.split("\n\n")

rooms = {}
current_id = ""
for data_idx in range(len(data_raw)):
    match data_idx % 3:
        case 0: # Room "X":
            room_id = data_raw[data_idx].replace("\"", "").replace(":", "").split(" ")[-1]
            current_id = room_id
            rooms[room_id] = []
        case 1: # recursive room
            rooms[current_id].append([[ y for y in x ] for x in data_raw[data_idx].split("\n") ])
        case 2: # mundane room
            rooms[current_id].append([[ int(y) for y in x.replace(".", "0").replace("#", "1") ] for x in data_raw[data_idx].split("\n") ])
print(rooms)
room_width = len(rooms["T"][0][0])
room_height = len(rooms["T"][0])

prev_workshop = []
workshop = rooms["T"].copy() # since we start from T
for depth in range(8):
    prev_workshop = workshop.copy()
    width = len(workshop)
    workshop = [ [ 0 for x in range(room_width**(depth+2)) ] for y in range(room_height**(depth+2)) ]
    print(len(workshop))