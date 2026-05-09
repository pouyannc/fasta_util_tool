# Fasta Analysis Tool

Command line utility that parses a multi-fasta file and outputs information about its sequence reads, such as open reading frames and repeats.

Built for final assignment of the Python for Genomic Data Science course from John Hopkins University on Coursera.

## Usage

```bash
main.py [FLAGS] <filename>
```

## Arguments

### Mandatory

- `filename`  
  Path to the input file.

### Optional Flags

- `-f <reading frame>`  
  Reading frame to use.  
  Accepted values: `1`, `2`, or `3`  
  Default: `1`

- `-r <repeat length>`  
  Repeat length value.  
  Default: `3`
