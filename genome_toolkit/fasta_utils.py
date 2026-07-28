"""
fasta_utils.py

FASTA file parser for the Genome Annotation Toolkit.
"""

from pathlib import Path
from Bio import SeqIO


class FASTAParser:
    """
    Reads FASTA files and stores sequences by chromosome/contig ID.
    """

    def __init__(self, filepath: str):
        self.filepath = Path(filepath)

    def load_sequences(self) -> dict[str, str]:
        """
        Load sequences from a FASTA file.
        """
        sequences = {}

        for record in SeqIO.parse(self.filepath, "fasta"):
            sequences[record.id] = str(record.seq)

        return sequences