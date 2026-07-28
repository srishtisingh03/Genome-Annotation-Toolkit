"""
extractor.py

Extract DNA sequences using GFF3 annotations and genome FASTA.
"""

from genome_toolkit.models import Gene


class SequenceExtractor:
    """
    Extract DNA sequences for genes from a genome FASTA.
    """

    def __init__(self, sequences: dict[str, str]):
        self.sequences = sequences

    def extract_gene_sequence(self, gene: Gene) -> str:
        """
        Extract the DNA sequence corresponding to a Gene object.
        """

        chromosome = self.sequences.get(gene.seqid)

        if chromosome is None:
            raise ValueError(f"Chromosome '{gene.seqid}' not found in FASTA.")

        # GFF3 uses 1-based inclusive coordinates.
        return chromosome[gene.start - 1:gene.end]