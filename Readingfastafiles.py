! pip install Bio
! pip install SeIO
from Bio import SeqIO
record=SeqIO.read("sequence.fasta","fasta")
print(record.id)
print(record.description)
print(len(record))

# for multiple fasta files
for record in  SeqIO.parse("sequence.fasta","fasta"):
print(record.id)
print(record.description)
print(len(record))
print("-"*30)


