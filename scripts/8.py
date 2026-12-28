import math

with open("../inputs/input8") as f:
    # opening data and splitting by newline
    data = f.read().split("\n")

seed = data[0].split(" ")[-1] # get seed, start, and length
start = int(data[1].split(" ")[-1])
length = int(data[2].split(" ")[-1])

string = seed
step = 1
# this code is actually dead simple (among all other tasks)
while True:
    string += string[step-1:step*2-1][::-1] # get string at idx [step-1 ; step*2 - 1] (*2 because of adding +1 after each step) and reversing it
    step += 1
    if len(string) >= start+length: # if length is at (start+length), print it
        print(f"8.1. Ciphered code: {string[start-1:start+length-1]} (..{string[start-(len(string)-start):]}..)")
        break

start += 100000000000000

# now we need to go backwards
string_found = ""
for let_idx in range(length+10):
    start_idx = start + let_idx - len(seed) - 5 # we actually need to start counting from the extended part
    while start_idx > 0:
        # this one requires explanation
        # so the series of 1+2+3+4+..+n is actually arithmetic progression (or triangular numbers)
        # and the formula to it is "sum = n(n+1) / 2"
        # multiply by 2, we get 2sum = n(n+1)
        # move 2sum right, we get "n^2 + n - 2sum = 0"
        # and since this sum is mostly COMICALLY HUGE, the only positive sqrt will be
        # x = (sqrt(1 + 8sum) - 1) / 2
        # we ceil it since the root might be not integer, we don't round it because the integer step is at the last letter of slice
        # from there i think you can see why not rounding/flooring
        step_n = math.ceil((math.sqrt(1 + 8 * start_idx) - 1) / 2)
        # read above, since the int step is at the end of slice, we get the previous step idx + 1
        # (n-1)(n-1+1) / 2 = n(n-1) / 2
        start_pos_abs = step_n * (step_n - 1) // 2 + 1
        # we get relative position of desired letter
        rel_pos_let = start_idx - start_pos_abs
        # and flip it
        rel_pos_flipped = step_n - 1 - rel_pos_let
        # new idx is step + flipped pos - seed length
        start_idx = step_n + rel_pos_flipped - len(seed)

    # once we land at 0 or less, subtract one and get found letter!
    string_found += seed[(start_idx-1)%len(seed)]

# there you go
print(f"8.2. HYPERCiphered code: {string_found[5:-5]} (..{string_found}..)")