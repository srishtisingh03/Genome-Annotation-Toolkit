"""
Test script for the Sequence Extractor.
"""

from genome_toolkit.parser import GFFParser
from genome_toolkit.fasta_utils import FASTAParser
from genome_toolkit.extractor import SequenceExtractor


def main():
    # Load annotations
    gff_parser = GFFParser("sample_data/annotation.gff3")
    genes = gff_parser.parse()

    # Load genome sequences
    fasta_parser = FASTAParser("sample_data/genome.fa")
    sequences = fasta_parser.load_sequences()

    # Create extractor
    extractor = SequenceExtractor(sequences)

    print("=" * 50)
    print("Gene Sequence Extraction")
    print("=" * 50)

    for gene in genes:
        sequence = extractor.extract_gene_sequence(gene)

        print(f"Gene ID : {gene.gene_id}")
        print(f"Strand  : {gene.strand}")
        print(f"Length  : {len(sequence)} bp")
        print(f"Sequence: {sequence}")
        print("-" * 50)


if __name__ == "__main__":
    main()