"""
models.py

Data models used throughout the Genome Annotation Toolkit.
"""

from dataclasses import dataclass
from typing import Dict


@dataclass(slots=True)
class Gene:
    """
    Represents a gene parsed from a GFF3 annotation.
    """

    seqid: str
    source: str
    feature_type: str
    start: int
    end: int
    score: str
    strand: str
    phase: str
    attributes: Dict[str, str]

    @property
    def length(self) -> int:
        """Length of the gene in base pairs."""
        return self.end - self.start + 1

    @property
    def gene_id(self) -> str:
        """Return gene ID if present."""
        return self.attributes.get("ID", "")

    @property
    def gene_name(self) -> str:
        """Return gene name if present."""
        return self.attributes.get("Name", "")