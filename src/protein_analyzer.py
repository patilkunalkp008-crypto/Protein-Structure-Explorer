print("Protein Structure Explorer Started!")
from pathlib import Path
from collections import Counter
import csv

from Bio.PDB import PDBParser, is_aa
from Bio.SeqUtils import seq1
import matplotlib.pyplot as plt


# ==================================
# 1. PROJECT FOLDER
# ==================================

PROJECT_DIR = Path(
    r"C:\Users\patil\Documents\Protein-Structure-Explorer"
)

PDB_FILE = PROJECT_DIR / "data" / "1CRN.pdb"
RESULTS_DIR = PROJECT_DIR / "results"

RESULTS_DIR.mkdir(exist_ok=True)


# ==================================
# 2. LOAD PROTEIN STRUCTURE
# ==================================

if not PDB_FILE.exists():

    print("Error: PDB file not found!")

else:

    parser = PDBParser(QUIET=True)

    structure = parser.get_structure(
        "protein", str(PDB_FILE)
    )


    # ==================================
    # 3. EXTRACT AMINO ACID SEQUENCE
    # ==================================

    for chain in structure[0]:

        residues = [
            residue for residue in chain
            if is_aa(residue, standard=True)
        ]

        sequence = "".join(
            seq1(residue.get_resname())
            for residue in residues
        )

        if not sequence:
            continue

        print("\n==============================")
        print("      PROTEIN ANALYSIS")
        print("==============================")

        print("Chain:", chain.id)
        print("Protein sequence:", sequence)
        print("Total amino acids:", len(sequence))


        # ==================================
        # 4. AMINO ACID COMPOSITION
        # ==================================

        amino_acid_counts = Counter(sequence)

        print("\n--- AMINO ACID COMPOSITION ---")

        for aa, count in sorted(
            amino_acid_counts.items()
        ):

            percentage = (
                count / len(sequence)
            ) * 100

            print(
                aa,
                "| Count:", count,
                "| Percentage:", round(percentage, 2), "%"
            )


        # ==================================
        # 5. MOST AND LEAST FREQUENT
        # ==================================

        max_count = max(amino_acid_counts.values())
        min_count = min(amino_acid_counts.values())

        print("\n--- MOST FREQUENT AMINO ACIDS ---")

        for aa, count in sorted(amino_acid_counts.items()):
            if count == max_count:
                print(aa, ":", count)

        print("\n--- LEAST FREQUENT AMINO ACIDS ---")

        for aa, count in sorted(amino_acid_counts.items()):
            if count == min_count:
                print(aa, ":", count)


        # ==================================
        # 6. EXPORT CSV REPORT
        # ==================================

        csv_path = (
            RESULTS_DIR /
            f"amino_acid_report_chain_{chain.id}.csv"
        )

        with open(
            csv_path,
            "w",
            newline="",
            encoding="utf-8"
        ) as file:

            writer = csv.writer(file)

            writer.writerow([
                "Amino Acid",
                "Count",
                "Percentage"
            ])

            for aa, count in sorted(
                amino_acid_counts.items()
            ):

                percentage = (
                    count / len(sequence)
                ) * 100

                writer.writerow([
                    aa,
                    count,
                    round(percentage, 2)
                ])

        print("\nCSV report saved successfully:")
        print(csv_path)


        # ==================================
        # 7. GENERATE COMPOSITION CHART
        # ==================================

        amino_acids = sorted(
            amino_acid_counts.keys()
        )

        counts = [
            amino_acid_counts[aa]
            for aa in amino_acids
        ]

        plt.figure(figsize=(10, 5))

        plt.bar(amino_acids, counts)

        plt.title("Amino Acid Composition")
        plt.xlabel("Amino Acids")
        plt.ylabel("Count")

        plt.tight_layout()


        # ==================================
        # 8. SAVE CHART
        # ==================================

        chart_path = (
            RESULTS_DIR /
            f"amino_acid_composition_chain_{chain.id}.png"
        )

        plt.savefig(chart_path, dpi=300)

        print("\nChart saved successfully:")
        print(chart_path)

        plt.show()
        plt.close()


# ==================================
# 9. COMPLETION MESSAGE
# ==================================

print("\n==============================")
print("PROTEIN ANALYSIS COMPLETED!")
print("==============================")
