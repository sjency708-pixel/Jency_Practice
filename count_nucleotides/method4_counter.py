from collections import Counter
dna=input("Enter the DNA sequence: ")
count=Counter(dna)
print(count.values())