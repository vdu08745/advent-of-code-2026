
storage = []
with open('day1/input') as f:
    lines = f.readlines()

for line in lines:
    storage.append(int(line))

count = 0
check = []
for i in range(len(storage)):
    for j in range(len(storage)):
        if storage[i] == storage[j]:
            count += 1
    check.append([storage[i], count])
    #reset count
    count = 0

#top 3
def find_min_value(ls):
    min_index=0
    min_value = ls[min_index][0]
    min_count  = ls[min_index][1]
    for i, val in enumerate(ls):
        if ls[i][1] < min_count:
            min_index = i
            min_value = ls[min_index][0]
            min_count  = ls[min_index][1]

    return min_value, min_index, min_count

def pop_ls(ls, index):
    ls.pop(index)
    return ls

def multiply(ls):
    mult = 1
    for val in ls:
        mult *= val
    return mult

mult_ls =[]
for i in range(3):
    min_value, min_index, min_count = find_min_value(check)
    print(f"Min value: {min_value} with index: {min_index} and count: {min_count}")
    check = pop_ls(check, min_index)
    mult_ls.append(min_value)

print(f"Multiplied top 3 values: {multiply(mult_ls)}")