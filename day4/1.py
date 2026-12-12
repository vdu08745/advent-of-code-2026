
PATTERN = 'roygbv'


with open('day4/input','r') as f:
    barcode = [line.strip() for line in f.readlines()]


def mult_seq(original_seq, instruction):
    count = 1
    seq=''
    while len(seq) <= len(original_seq):
        seq =  count * instruction
        count += 1
    
    # cut off abundant
    seq = seq[:len(original_seq)]
    return seq == original_seq

def get_unknow_length(seq):
    tracking_idex = []
    for i in range(len(seq)):
        if seq[i] == '?':
            tracking_idex.append(i)

    return len(tracking_idex)

def shortest_seq(original_seq, pattern = PATTERN): #abca?c

    unknow_length = get_unknow_length(original_seq)


    if original_seq == '?' * len(original_seq):
        length = 1
    else:
        length = 0
        instruction = ''
        for i in range(len(original_seq)):
            if original_seq[i] != '?':
                instruction += original_seq[i]
                if mult_seq(original_seq, instruction):
                    length = len(instruction)
            else:
                tracking_length = []
                for count in unknow_length:
                    for char in pattern:      
                    #repace value
                        instruction += char
                    if mult_seq(original_seq, instruction):
                        length = len(instruction) 
                    else:
                        instruction = instruction[:len(instruction)-1]
                        
                tracking_length.append(instruction)
        print(f'original seq: {original_seq} . instruction: {min(tracking_length)}')
    return length

def cal(code):
    total = 0 
    for line in code:
        total += shortest_seq(line)

    return total

print(cal(barcode))