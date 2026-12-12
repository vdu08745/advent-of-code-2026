def mult_seq(original_seq, instruction):
    count = 1
    seq=''
    while len(seq) <= len(original_seq):
        seq =  count * instruction
        count += 1
    
    # cut off abundant
    seq = seq[:len(original_seq)]
    print(original_seq)
    print(seq)
    for i in range(len(original_seq)):
        if original_seq[i] != '?':
            if original_seq[i] != seq[i]:
                
                return False 
    return True

print(mult_seq('abca?c','abc'))