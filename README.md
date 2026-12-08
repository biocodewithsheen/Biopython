<h2>In Silico Analysis of the COX1 Gene: FASTA Processing, Transcription and Protein Translation Using Biopython </h2>


reading a FASTA file, transcribing it to mRNA and translating it to protein using Biopython. Built and run in **Google Colab**, using the **cox1 (cytochrome c oxidase subunit I)** gene downloaded from **NCBI**

<h2> Contents</h2>

<h3>Steps</h3>
- [Getting the sequence from NCBI]
- [Uploading the file to Google colab]
- [Code]
- [Expected output]


<h3> Getting the sequence from NCBI</h3>

1. Go to [ncbi.nlm.nih.gov/nuccore](https://www.ncbi.nlm.nih.gov/nuccore).
2. Search for the cox1 gene of Homo sapiens 
3. Open the record.
4. Click **Send to** > **Complete Record** > **File** > Format: **FASTA** > **Create File**.
5. Save the file as `sequence.fasta`.

<h3> Uploading the file to Google colab by running command</h3>

```python
from google.colab import files
files.upload()
```


<h2>  Code </h2>
<ol type="1">
<li>Imports Biopython's SeqIO module. This is the part of Biopython that reads and writes sequence files. </li>
<li>Reads the FASTA file. The read function loads the file as a single record. It expects exactly one sequence in the file. If the file contains several sequences, the parse function should be used instead, which goes through the records one by one.</li>
<li> Prints basic information. The record's identifier (the accession), its full description (the header line) and its length in nucleotides.</li>
<li> Extracts the DNA sequence from the record.</li>
<li> Transcribes the DNA to mRNA. Every thymine (T) is replaced with uracil (U). The method is called transcribe.</li>
<li> Translates the mRNA to protein. Each group of three bases (codon) is converted into an amino acid.</li>
<li> Prints the DNA, mRNA and protein for comparison.</li>




<h3> Expected output</h3>

- `record.id`: the accession,OM986073.1

- `record.description`:gives  the full FASTA header
OM986073.1 Homo sapiens isolate Mitochondrion cytochrome c oxidase subunit I (COX1) gene, partial cds; mitochondrial
- `len(record)`: gives the number of nucleotides
1542
- Three sequences: the DNA, its mRNA (T replaced by U) and the translated protein

<h4> Notes </h4>

- `SeqIO.read` vs `SeqIO.parse`**: `read` expects exactly one record. If your file has several sequences, loop over them instead:

  
- Reading frame: `translate()` starts from the first base. If your sequence contains UTRs or does not start at the ATG, the protein will be wrong. Slice to the start codon first, or use `to_stop=True`:

  ```python
  protein = mrna.translate(to_stop=True)
  ```

- # Requirements

- Python 3
- Biopython

