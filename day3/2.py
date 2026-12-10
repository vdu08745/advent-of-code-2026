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
    return ((loc2[0] - loc1[0])**2 + (loc2[1] - loc1[1])**2)

def find_square(ls):
    location = set()
    
    for i in range(len(ls)):
        for j in range(i+1, len(ls)):
            loc1 = ls[i]
            loc2 = ls[j]
            d12 = distance(loc1, loc2)
            # add to tracking ls
        
            for k in range(j+1, len(ls)):
                loc3 = ls[k]
                if distance(loc1, loc3) == d12:
                    for h in range(k+1, len(ls)):
                        loc4 = ls[h]
                        if distance(loc2, loc4) == d12 and distance(loc3,loc4) == d12 and distance(loc1,loc4) == 2*d12:
                            print(loc1,loc2,loc3,loc4)
                            location.add((loc1,loc2,loc3,loc4))
    return len(location)

final = find_square(mapped)
print(final)
