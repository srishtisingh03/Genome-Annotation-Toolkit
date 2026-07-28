"""
gc_content.py

GC content analysis for DNA sequences.
"""


class GCContentCalculator:
    """
    Calculate GC content for DNA sequences.
    """

    @staticmethod
    def gc_percentage(sequence: str) -> float:
        """
        Calculate GC percentage of a DNA sequence.
        """

        if not sequence:
            return 0.0

        sequence = sequence.upper()

        gc_count = sequence.count("G") + sequence.count("C")

        return (gc_count / len(sequence)) * 100

    @staticmethod
    def at_percentage(sequence: str) -> float:
        """
        Calculate AT percentage of a DNA sequence.
        """

        if not sequence:
            return 0.0

        sequence = sequence.upper()

        at_count = sequence.count("A") + sequence.count("T")

        return (at_count / len(sequence)) * 100