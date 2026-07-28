"""
Command Line Interface for Genome Annotation Toolkit.
"""

import typer
from genome_toolkit.parser import GFFParser
from genome_toolkit.fasta_utils import FASTAParser
from genome_toolkit.extractor import SequenceExtractor
from genome_toolkit.gc_content import GCContentCalculator
from genome_toolkit.exporter import CSVExporter

app = typer.Typer(help="Genome Annotation Toolkit")


@app.command()
def analyze(
    gff: str = typer.Option(..., help="Path to GFF3 annotation file"),
    fasta: str = typer.Option(..., help="Path to FASTA genome file"),
    output: str = typer.Option("gene_statistics.csv", help="Output CSV file"),
):
    """Analyze a genome annotation and export statistics."""

    genes = GFFParser(gff).parse()
    genome = FASTAParser(fasta).load_sequences()
    extractor = SequenceExtractor(genome)

    results = []

    for gene in genes:
        sequence = extractor.extract_gene_sequence(gene)

        results.append({
            "Gene ID": gene.gene_id,
            "Chromosome": gene.seqid,
            "Length": len(sequence),
            "GC %": round(GCContentCalculator.gc_percentage(sequence), 2),
            "AT %": round(GCContentCalculator.at_percentage(sequence), 2),
        })

    CSVExporter.export_gene_statistics(results, output)

    typer.echo("✅ Analysis complete!")
    typer.echo(f"Results written to: {output}")


if __name__ == "__main__":
    app()