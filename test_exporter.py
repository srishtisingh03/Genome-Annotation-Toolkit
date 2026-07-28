"""
Test script for CSV Exporter.
"""

from genome_toolkit.parser import GFFParser
from genome_toolkit.fasta_utils import FASTAParser
from genome_toolkit.extractor import SequenceExtractor
from genome_toolkit.gc_content import GCContentCalculator
from genome_toolkit.exporter import CSVExporter


def main():
    genes = GFFParser("sample_data/annotation.gff3").parse()

    genome = FASTAParser("sample_data/genome.fa").load_sequences()

    extractor = SequenceExtractor(genome)

    results = []

    for gene in genes:
        sequence = extractor.extract_gene_sequence(gene)

        results.append({
            "Gene ID": gene.gene_id,
            "Chromosome": gene.seqid,
            "Length": len(sequence),
            "GC %": round(GCContentCalculator.gc_percentage(sequence), 2),
            "AT %": round(GCContentCalculator.at_percentage(sequence), 2)
        })

    CSVExporter.export_gene_statistics(results, "gene_statistics.csv")

    print("CSV exported successfully!")


if __name__ == "__main__":
    main()