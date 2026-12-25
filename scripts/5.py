import sys
sys.setrecursionlimit(30000)

with open("../inputs/input5") as f:
    # opening data and splitting by space
    data = f.read().split(" ")

# functions, i originally wanted to parse data as a list of lambda but for some reason it didn't work
def add_digit(disp: int, add: str):
    return int(str(disp)+add) if int(str(disp)+add) < 10000 else disp

def multiply(disp: int, mul: int):
    return disp * mul if disp * mul < 10000 else disp

def divide(disp: int, div: int):
    return disp // div

def replace(disp: int, a: int, b: int):
    return int(str(disp).replace(str(a), str(b)))

def to_oct(disp: int):
    return int(oct(disp).removeprefix("0o")) if int(oct(disp).removeprefix("0o")) < 10000 else disp

def backspace(disp: int):
    return int(str(disp)[:-1]) if len(str(disp)[:-1]) > 0 else 0

found_nums = [] # all the unique numbers found
# for some reason, the first buttons are not necessarily [A]'s or 0, despite other buttons doing nothing on 0
for button1 in range(len(data)): # that is just a nested for loop, for 5.1 we can just create a 3-nested one
    display = 0 # setting display to 0 (to display on previous loop for next ones)
    token1 = data[button1].removeprefix("[").removesuffix("]") # parsing data
    if token1 == "bksp": # these are as simple as reading
        display = backspace(display)
    elif token1 == "oct":
        display = to_oct(display)
    elif token1.isdigit(): # if it's just a digit (0-9)
        display = add_digit(display, token1)
    elif token1.removeprefix("*").isdigit(): # if we delete an asterisk, is it digit (*A)
        display = multiply(display, int(token1.removeprefix("*")))
    elif token1.removeprefix("/").isdigit(): # if we delete a slash, is it digit (/A)
        display = divide(display, int(token1.removeprefix("/")))
    elif token1[0].isdigit() and token1[-1].isdigit(): # if the leftmost and rightmost symbols are digits (A->B)
        display = replace(display, int(token1[0]), int(token1[-1]))
    display1 = display
    for button2 in range(len(data)):
        display = display1
        token2 = data[button2].removeprefix("[").removesuffix("]")
        if token2 == "bksp":
            display = backspace(display)
        elif token2 == "oct":
            display = to_oct(display)
        elif token2.isdigit():
            display = add_digit(display, token2)
        elif token2.removeprefix("*").isdigit():
            display = multiply(display, int(token2.removeprefix("*")))
        elif token2.removeprefix("/").isdigit():
            display = divide(display, int(token2.removeprefix("/")))
        elif token2[0].isdigit() and token2[-1].isdigit():
            display = replace(display, int(token2[0]), int(token2[-1]))
        display2 = display
        for button3 in range(len(data)):
            display = display2
            token3 = data[button3].removeprefix("[").removesuffix("]")
            if token3 == "bksp":
                display = backspace(display)
            elif token3 == "oct":
                display = to_oct(display)
            elif token3.isdigit():
                display = add_digit(display, token3)
            elif token3.removeprefix("*").isdigit():
                display = multiply(display, int(token3.removeprefix("*")))
            elif token3.removeprefix("/").isdigit():
                display = divide(display, int(token3.removeprefix("/")))
            elif token3[0].isdigit() and token3[-1].isdigit():
                display = replace(display, int(token3[0]), int(token3[-1]))

            if display not in found_nums: # write display to found_nums if it's not in that list
                found_nums.append(display)
print(f"5.1. All numbers up to 3 presses: {sum(found_nums)}")

# 5.2. WIP
found_nums = []
def compute_cycle(disp: int, iteration: int, repeat: int):
    for button in range(len(data)):
        displ = disp
        d = displ
        token = data[button].removeprefix("[").removesuffix("]")
        if token == "bksp":
            displ = backspace(displ)
        elif token == "oct":
            displ = to_oct(displ)
        elif token.isdigit():
            displ = add_digit(displ, token)
        elif token.removeprefix("*").isdigit():
            displ = multiply(displ, int(token.removeprefix("*")))
        elif token.removeprefix("/").isdigit():
            displ = divide(displ, int(token.removeprefix("/")))
        elif token[0].isdigit() and token[-1].isdigit():
            displ = replace(displ, int(token[0]), int(token[-1]))

        if displ not in found_nums:
            found_nums.append(displ)
        if iteration < repeat:
            compute_cycle(displ, iteration + 1, repeat)
        # if iteration >= 13: return
        # if displ == d:
        #     if flagging == 1: return
        #     compute_cycle(displ, iteration+1, flagging + 1)
        # else:
        #     compute_cycle(displ, iteration + 1, flagging)


compute_cycle(0, 0, 9)
found_nums.sort()
print(found_nums)
print(f"5.2. All numbers up to any presses: {sum(found_nums)}")