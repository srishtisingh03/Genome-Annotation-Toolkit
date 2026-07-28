"""
parser.py

Parser for GFF3 genome annotation files.
"""

from pathlib import Path
from typing import List, Dict

from genome_toolkit.models import Gene


class GFFParser:
    """
    Parser for GFF3 annotation files.
    """

    def __init__(self, filepath: str):
        self.filepath = Path(filepath)

    def parse_attributes(self, attribute_string: str) -> Dict[str, str]:
        """
        Convert the GFF3 attributes column into a dictionary.
        Example:
        ID=gene1;Name=ABC
        ->
        {"ID": "gene1", "Name": "ABC"}
        """

        attributes = {}

        if attribute_string.strip() == ".":
            return attributes

        for item in attribute_string.split(";"):
            if "=" in item:
                key, value = item.split("=", 1)
                attributes[key] = value

        return attributes
    def parse(self) -> List[Gene]:
        """
        Parse the GFF3 file and return a list of Gene objects.
        """

        genes = []

        with self.filepath.open("r", encoding="utf-8") as file:

            for line in file:

                line = line.strip()

                # Skip blank lines and comments
                if not line or line.startswith("#"):
                    continue

                columns = line.split("\t")

                # A valid GFF3 line must have exactly 9 columns
                if len(columns) != 9:
                    continue

                (
                    seqid,
                    source,
                    feature_type,
                    start,
                    end,
                    score,
                    strand,
                    phase,
                    attributes,
                ) = columns

                # We only store genes for now
                if feature_type != "gene":
                    continue

                gene = Gene(
                    seqid=seqid,
                    source=source,
                    feature_type=feature_type,
                    start=int(start),
                    end=int(end),
                    score=score,
                    strand=strand,
                    phase=phase,
                    attributes=self.parse_attributes(attributes),
                )

                genes.append(gene)

        return genes