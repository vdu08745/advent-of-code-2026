import math

with open ('day3/input', 'r') as f:
    map = f.readlines()

mapped = []
#get location of the tree
for i in range(len(map)):
    for j in range(len(map[i])):
        if map[i][j] =='#':
            mapped.append((i,j))
print(mapped)


def flaten(loc, ls):
    for val in loc:
        ls.append(val)
    return ls


def distance(loc1, loc2):
    return math.sqrt((loc2[0] - loc1[0])**2 + (loc2[1] - loc1[1])**2)

def find_square(ls):
    location = []
    for loc1 in ls:
        for loc2 in ls:
            if distance(loc1, loc2) > 0:
                #4 location make into square
                print(distance(loc1, loc2))



find_square(mapped)