with open("../inputs/input11") as f:
    # opening data and splitting by newline
    data = f.read().split("\n")

# 11.1. 2026 -> CODE
acc = 2026
for instr in data:
    tokenized = instr.split(" ")
    do_instr = True
    if tokenized[-4] == "if": # ... if acc <> X
        if tokenized[-2] == "<" and acc >= int(tokenized[-1]):
            do_instr = False
        elif tokenized[-2] == ">" and acc <= int(tokenized[-1]):
            do_instr = False
    if do_instr:
        if tokenized[2] == "acc": # acc = >acc< + X
            acc += int(tokenized[4])
        else: # acc = X - acc
            acc = int(tokenized[2]) - acc

print(f"11.1. Converting 2026 to a code: {acc}")

# 11.2. do you have infinite free time?? (wip)

def check(pointer: int, accum: list):
    tokenized = data[pointer].split(" ")
    new_accums = []
    for a in accum:
        if_detected = None
        if tokenized[-4] == "if":  # ... if acc <> X
            if tokenized[-2] in ("<", ">"):
                if_detected = (tokenized[-2], int(tokenized[-1]))
        if if_detected is None:
            if tokenized[2] == "acc":  # acc = >acc< + X
                new_accums.append(a - int(tokenized[4]))
            else: # acc = X - acc
                new_accums.append(int(tokenized[2]) - a)
        else:
            if if_detected[0] == "<":
                for i in range(if_detected[1]):
                    new_accums.append(a - int(tokenized[4]))

    if pointer != 0:
        return check(pointer-1, accum)

acc = 0
found = []
while True:
    if check(acc, 2026):
        found.append(acc)
        print(found)
    acc += 1