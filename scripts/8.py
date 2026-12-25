from tqdm import tqdm

with open("../inputs/input8") as f:
    # opening data and splitting by newline
    data = f.read().split("\n")

seed = data[0].split(" ")[-1] # get seed, start, and length
start = int(data[1].split(" ")[-1])
length = int(data[2].split(" ")[-1])

string = seed
step = 1
# this code is actually dead simple (among all others)
while True:
    string += string[step-1:step*2-1][::-1] # get string at idx [step-1 ; step*2 - 1] (*2 because of adding +1 after each step) and reversing it
    step += 1
    if len(string) >= start+length: # if length is at (start+length), print it
        print(f"8.1. Ciphered code: {string[start-1:start+length-1]} (..{string[start-(len(string)-start):]}..)")
        break

string = seed
step = 1
length += 100000000000000
# someday.................. (there has to be some math formula, i just don't know it for now)
with tqdm(desc="Size") as pbar:
    while True:

        string += string[step-1:step*2-1][::-1]
        step += 1
        pbar.update(1)
        if len(string) >= start+length:
            print(f"8.2. HYPERCiphered code: {string[start-1:start+length-1]} (..{string[start-(len(string)-start):]}..)")
            break