"""
Test script for the FASTA parser.
"""

from genome_toolkit.fasta_utils import FASTAParser


def main():
    parser = FASTAParser("sample_data/genome.fa")

    sequences = parser.load_sequences()

    print("=" * 40)
    print("FASTA Summary")
    print("=" * 40)

    print(f"Total sequences: {len(sequences)}\n")

    for seq_id, sequence in sequences.items():
        print(f"Sequence ID : {seq_id}")
        print(f"Length      : {len(sequence)} bp")
        print(f"First 30 bp : {sequence[:30]}")
        print("-" * 40)


if __name__ == "__main__":
    main()