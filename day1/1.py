
storage = []
with open('day1/input') as f:
    lines = f.readlines()

for line in lines:
    storage.append(int(line))

count = 0
check = []
for i in range(len(storage) - 1):
    for j in range(i + 1, len(storage)):
        if storage[i] == storage[j]:
            count += 1
    check.append([storage[i], count])
    #reset count
    count = 0

#top 3
def find_max_value(ls):
    max_index = 0
    for i, val in enumerate(ls):
        if ls[i][1] > max_index:
            max_index = i
    
    return ls[max_index][0], ls[max_index][1]

def pop_ls(ls, index):
    ls.pop(index)
    return ls


for i in range(3):
    max_value, max_index = find_max_value(check)
    print(f"Max value: {max_value} with idex: {max_index}")
    check = pop_ls(check, max_index)
