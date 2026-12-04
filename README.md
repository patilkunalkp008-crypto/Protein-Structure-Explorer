# Protein-Structure-Explorer

Python project for analyzing protein structures and amino acid composition using bioinformatics.

## Project Features

- Reads a protein structure from a PDB file (1CRN, crambin)
- Extracts the amino acid sequence of each chain
- Calculates amino acid count and percentage composition
- Finds the most and least frequent amino acids
- Exports a CSV report
- Generates and saves a bar chart of amino acid composition

## Analysis Output

For chain A of 1CRN:

- Total amino acids: 46
- Most frequent: C (Cysteine) and T (Threonine), 6 each
- Least frequent: D, E, F and L, 1 each

## Results

Output files are saved in the results folder:

- amino_acid_report_chain_A.csv (Amino Acid, Count, Percentage)
- amino_acid_composition_chain_A.png (bar chart)

![Amino Acid Composition](results/amino_acid_composition_chain_A.png)

## Installation and Usage

1. Clone the repository:

   
   git clone https://github.com/patilkunalkp008-crypto/Protein-Structure-Explorer.git
   

2. Install the required libraries:

   
   pip install biopython matplotlib
   

3. Open src/protein_analyzer.py and change PROJECT_DIR to the path of the project folder on your computer.

4. Run the script:

   
   python src/protein_analyzer.py
   

## Project Structure


Protein-Structure-Explorer/
├── data/        (1CRN.pdb)
├── src/         (protein_analyzer.py)
├── results/     (CSV report and PNG chart)
├── README.md
├── LICENSE
└── .gitignore


## Project Status

Completed: sequence extraction, amino acid composition, CSV report and visualization.

## License

MIT License
