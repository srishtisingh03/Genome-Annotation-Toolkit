"""
statistics.py

Genome statistics module for the Genome Annotation Toolkit.
"""

from collections import Counter
from genome_toolkit.models import Gene


class GenomeStatistics:
    """
    Calculates statistics from a list of Gene objects.
    """

    def __init__(self, genes: list[Gene]):
        self.genes = genes

    def total_genes(self) -> int:
        """Return the total number of genes."""
        return len(self.genes)

    def chromosome_count(self) -> int:
        """Return the number of unique chromosomes."""
        chromosomes = {gene.seqid for gene in self.genes}
        return len(chromosomes)

    def average_gene_length(self) -> float:
        """Return the average gene length."""
        if not self.genes:
            return 0.0

        total_length = sum(gene.length for gene in self.genes)
        return total_length / len(self.genes)

    def longest_gene(self) -> Gene:
        """Return the longest gene."""
        if not self.genes:
            raise ValueError("No genes available.")

        return max(self.genes, key=lambda gene: gene.length)

    def shortest_gene(self) -> Gene:
        """Return the shortest gene."""
        if not self.genes:
            raise ValueError("No genes available.")

        return min(self.genes, key=lambda gene: gene.length)

    def genes_per_chromosome(self) -> dict[str, int]:
        """Return the number of genes on each chromosome."""
        chromosome_counts = Counter()

        for gene in self.genes:
            chromosome_counts[gene.seqid] += 1

        return dict(chromosome_counts)