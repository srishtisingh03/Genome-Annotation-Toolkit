"""
Test script for the Genome Annotation Toolkit parser.
"""

from genome_toolkit.parser import GFFParser
from genome_toolkit.statistics import GenomeStatistics


def main():
    # Create parser object
    parser = GFFParser("sample_data/annotation.gff3")

    # Parse the GFF3 file
    genes = parser.parse()

    # Create statistics object
    stats = GenomeStatistics(genes)

    # Print statistics
    print("=" * 40)
    print("Genome Statistics")
    print("=" * 40)

    print(f"Total genes       : {stats.total_genes()}")
    print(f"Chromosomes       : {stats.chromosome_count()}")
    print(f"Average length    : {stats.average_gene_length():.2f} bp")

    longest = stats.longest_gene()
    shortest = stats.shortest_gene()

    print(f"Longest gene      : {longest.gene_id} ({longest.length} bp)")
    print(f"Shortest gene     : {shortest.gene_id} ({shortest.length} bp)")

    print("\nGenes per chromosome")

    for chromosome, count in stats.genes_per_chromosome().items():
        print(f"{chromosome:<10} : {count}")

    print("\nGene Details")
    print("=" * 40)

    # Print details of each gene
    for gene in genes:
        print(f"Gene ID     : {gene.gene_id}")
        print(f"Gene Name   : {gene.gene_name}")
        print(f"Chromosome  : {gene.seqid}")
        print(f"Coordinates : {gene.start} - {gene.end}")
        print(f"Strand      : {gene.strand}")
        print(f"Length      : {gene.length} bp")
        print("-" * 40)


if __name__ == "__main__":
    main()