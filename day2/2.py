
PATTERN = "roygbv"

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

    return distance

def reverse_string(s):
    new_s = ''
    for char in s:



def sort_code(code, pattern):
    new_code =''
    
    for i in range(len(pattern, 1, -1)):
        for val in code:
            if char == val:
                new_code += val
            else:
                #find furthest character
                

    return new_code


def total_distance(code,pattern):
    ls = []
    for i in range(len(code)-1):
        ls.append(cal_distance(code[i], code[i+1], pattern))
    return sum(ls)


def main(code):
    sorted_code =sort_code(code, PATTERN)
    dist = total_distance(sorted_code,PATTERN)
    return sorted_code, dist

with open("day2/input") as f:
    code = f.read().strip()
code = 'r' + code



print(f'vrvbvg --> rvvvbg, a total distance of 33 | {main('rvvvbg')[0]} : {main('rvvvbg')[1]}')
print(f'True answer: {6*len(code)-5}')
print(f'Total Distance: {main(code)[1]}')
