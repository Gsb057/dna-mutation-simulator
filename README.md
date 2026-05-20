# DNA Mutation and Protein Translation Simulator

A beginner bioinformatics mini project built using Python.

This program allows users to:

* Enter a DNA sequence
* Perform different mutations:

  * Substitution
  * Insertion
  * Deletion
* Translate DNA into amino acid sequences using codons
* Detect:

  * Start codons
  * Stop codons
  * Frameshift mutations
  * Silent mutations
  * Missense mutations
  * Nonsense mutations
* Compare original and mutated proteins

## Features

* DNA sequence validation
* Codon-based protein translation
* Mutation analysis
* Protein comparison
* Simple terminal-based interface

## Technologies Used

* Python

## Concepts Used

* DNA mutations
* Genetic code / codons
* Protein translation
* Reading frames
* Basic bioinformatics logic

## Example

```text
Original DNA: ATGCTGTAA
Mutated DNA : ATGCGGTAA

Original Protein: ['Methionine', 'Leucine']
Mutated Protein : ['Methionine', 'Arginine']

Missense mutation detected.
```

## Future Improvements

* GUI interface
* FASTA file support
* Mutation report export
* Larger codon database improvements
* Better biological mutation classification
