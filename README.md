# Rosalind-Biopython-Practice
A modular Python framework that automates sequence engineering workflows, models dynamic population growth patterns, and calculates inheritance probabilities.

So I have solved a few of the Rosalind websites python quizes which I have shareed below. These are a in single Python program that solves advanced molecular biology, population growth, and genetic inheritance problems. The code is grouped into three independent modules inside the main script:

**1. Molecular Sequence Suite**
* `dna.count`: Scans raw DNA text strings and returns individual adenine, thymine, guanine, and cytosine base totals.
* `dna.replace("T", "U")`: Simulates biological transcription by processing the DNA template into unstable mRNA strands.
* `dna.translate(str.maketrans("ATGC", "TACG"))[::-1]`: Employs rapid mapping dictionaries to establish Watson-Crick base pairs, flipping the final array to generate the correct \(5' \rightarrow 3'\) reverse complement.

**2. Population Biomodeling Engines**
Standard Growth Simulator: Tracks generation counts over time by scaling rabbit loops alongside user-defined litter multiplication constants (\(k\)).
Mortal System Engine: Tracks lifespans by cycling population arrays down through index positions until they hit the age ceiling limit (\(m\)) and drop out of the live sum.

**3. Quantitative Mendelian Calculator**
Evaluates total matching combinations across finite pools containing homozygous dominant (\(k\)), heterozygous (\(m\)), and homozygous recessive (\(n\)) parent vectors.
Computes pure recessive pairing ratios to subtract from the absolute matrix sample space, arriving at a precise probability calculation for dominant allele generation.

## 📊 Sample Execution Output

```text
--- 1. Sequence Analysis ---
Base Counts: {'A': 4, 'T': 4, 'G': 4, 'C': 4}
mRNA: AUGCGAUCGAUCGAUC
Reverse Complement: GATCGATCGATCGCAT

--- 2. Population Modeling ---
Standard Growth (6 months, litter of 3): 40
Mortal Growth (81 months, 20 month lifespan): 1123490184

--- 3. Mendelian Genetics ---
Dominant Allele Probability (15k, 28m, 21n): 0.74102
```
