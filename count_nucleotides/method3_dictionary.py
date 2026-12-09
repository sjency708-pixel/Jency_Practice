dna=input('Enter the dna seq:')
dna_dict={'A':0, 'T':0, 'C':0, 'G':0}
for i in dna:
    if i in dna_dict:
        dna_dict[i]+=1
    else:
        print('Invalid')
print(dna_dict)