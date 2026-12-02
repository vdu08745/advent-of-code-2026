
PATTERN = "roygbv"
with open("day2/input") as f:
    code = f.read().strip()

print(code)
code = 'r' + code
def get_location(char, pattern):
    # get location
    for i in  range(len(pattern)):
        if char == pattern[i]:
            return i

def cal_distance(char1, char2, pattern):
    loc1 = get_location(char1, pattern)
    loc2 = get_location(char2, pattern)

    if loc1 > loc2:
        distance = len(pattern) - loc1 + loc2
    elif loc1 == loc2:
        distance = len(pattern)
    else:
        distance = loc2 - loc1
    print(distance)
    return distance

def total_distance(code,pattern):
    ls = []
    for i in range(len(code)-1):
        ls.append(cal_distance(code[i], code[i+1], pattern))
    return sum(ls)


print(f'Total Distance: {total_distance(code, PATTERN)}')