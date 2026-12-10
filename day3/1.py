import math

with open ('day3/input', 'r') as f:
    map = f.readlines()

mapped = []
#get location of the tree
for i in range(len(map)):
    for j in range(len(map[i])):
        if map[i][j] =='#':
            mapped.append((i,j))

# print(mapped)


def flaten(loc, ls):
    for val in loc:
        ls.append(val)
    return ls


def distance(loc1, loc2):
    return math.sqrt((loc2[0] - loc1[0])**2 + (loc2[1] - loc1[1])**2)

def find_square(ls):
    location = set()
    for i in range(len(ls)):
        for j in range(i+1, len(ls)):
            loc1 = ls[i]
            loc2 = ls[j]
            
            if loc1[1] == loc2[1] and loc1[0] != loc2[0]: #x1,y1 and x2, y2

                
                dis = abs(loc1[0] - loc2[0])
            
                #4 location make into square
                # find another corner
                for direction in [-1,1]:
                    x3 = loc1[0] * direction
                    y3 = loc1[1] + dis
                    x4 = loc2[0] * direction
                    y4 = y3
    
                if (x3,y3) in ls and (x4,y4) in ls and x3 != x4:
                    print((loc1, loc2, (x3,y3), (x4,y4)))
                    location.add((loc1, loc2, (x3,y3), (x4,y4)))
    return len(location)


final = find_square(mapped)
print(final)
