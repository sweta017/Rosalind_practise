from collections import Counter

# Read DNA sequence from input.txt
with open("input.txt", "r") as file:
    dna = file.read().strip().upper()

# Count nucleotides
counts = Counter(dna)

# Print in Rosalind's required format
print(" ".join(str(counts[b]) for b in "ACGT"))

#Explanation:
# The code above counts the occurrences of each nucleotide (A, C, G, T)
# using the Counter class from the collections module. It converts the DNA string to 
# uppercase to ensure consistency, counts the occurrences of each nucleotide, and 
# then prints the counts in the order of A, C, G, T separated by spaces.
#use of .join() method allows us to create a single string from the counts, 
# making it easy to read and interpret the results.