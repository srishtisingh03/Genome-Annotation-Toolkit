"""
Test script for the Genome Annotation Toolkit parser.
"""

from genome_toolkit.parser import GFFParser


def main():
    # Create parser object
    parser = GFFParser("sample_data/annotation.gff3")

    # Parse the GFF3 file
    genes = parser.parse()

    # Print summary
    print(f"\nTotal genes parsed: {len(genes)}\n")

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