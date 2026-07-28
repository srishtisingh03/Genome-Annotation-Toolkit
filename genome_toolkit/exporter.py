"""
exporter.py

Export genome analysis results to CSV.
"""

import csv


class CSVExporter:
    """
    Export analysis results to a CSV file.
    """

    @staticmethod
    def export_gene_statistics(results: list[dict], output_file: str) -> None:
        """
        Export gene statistics to a CSV file.
        """

        if not results:
            raise ValueError("No results to export.")

        fieldnames = results[0].keys()

        with open(output_file, "w", newline="") as csvfile:
            writer = csv.DictWriter(csvfile, fieldnames=fieldnames)

            writer.writeheader()

            for row in results:
                writer.writerow(row)