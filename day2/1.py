PATTERN = "roygbv"

with open("day2/input") as f:
    code = f.read()

print(code)

def get_location(char, code):
    # get location
    for i in  range(len(code)):
        if char == code[i]:
            return i
