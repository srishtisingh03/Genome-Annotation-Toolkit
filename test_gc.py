"""
Test script for GC Content Calculator.
"""

from genome_toolkit.parser import GFFParser
from genome_toolkit.fasta_utils import FASTAParser
from genome_toolkit.extractor import SequenceExtractor
from genome_toolkit.gc_content import GCContentCalculator


def main():
    # Load GFF3 annotations
    genes = GFFParser("sample_data/annotation.gff3").parse()

    # Load FASTA sequences
    genome = FASTAParser("sample_data/genome.fa").load_sequences()

    # Create extractor
    extractor = SequenceExtractor(genome)

    print("=" * 60)
    print("GC Content Analysis")
    print("=" * 60)

    for gene in genes:
        sequence = extractor.extract_gene_sequence(gene)

        gc = GCContentCalculator.gc_percentage(sequence)
        at = GCContentCalculator.at_percentage(sequence)

        print(f"Gene ID : {gene.gene_id}")
        print(f"Length  : {len(sequence)} bp")
        print(f"GC %    : {gc:.2f}")
        print(f"AT %    : {at:.2f}")
        print("-" * 60)


if __name__ == "__main__":
    main()