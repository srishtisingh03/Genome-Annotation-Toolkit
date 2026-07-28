# 🧬 Genome Annotation Toolkit

A modular Python toolkit for parsing **GFF3 annotations**, processing **FASTA genomes**, extracting gene sequences, computing genome statistics, calculating GC/AT content, and exporting results through an installable command-line interface.

---

## ✨ Features

- 📄 Parse GFF3 genome annotation files
- 🧬 Read and process FASTA genome sequences
- 🔍 Extract gene sequences
- 🔄 Automatic reverse complement for negative-strand genes
- 📊 Compute genome statistics
- 🧪 Calculate GC and AT content
- 📁 Export results to CSV
- 💻 Installable Command-Line Interface (CLI)
- 🏗️ Modular and object-oriented Python design

---

## 📂 Project Structure

```
Genome-Annotation-Toolkit/
│
├── genome_toolkit/
│   ├── models.py
│   ├── parser.py
│   ├── statistics.py
│   ├── fasta_utils.py
│   ├── extractor.py
│   ├── gc_content.py
│   ├── exporter.py
│   └── cli.py
│
├── sample_data/
│   ├── annotation.gff3
│   └── genome.fa
│
├── tests/
├── README.md
├── pyproject.toml
├── requirements.txt
└── LICENSE
```

---

## 🚀 Installation

Clone the repository:

```bash
git clone https://github.com/srishtisingh03/Genome-Annotation-Toolkit.git
```

Move into the project directory:

```bash
cd Genome-Annotation-Toolkit
```

Create a virtual environment (recommended):

```bash
conda create -n gat python=3.12
conda activate gat
```

Install the package:

```bash
pip install -e .
```

---

## 💻 Command Line Usage

Analyze a genome annotation:

```bash
genome-toolkit \
    --gff sample_data/annotation.gff3 \
    --fasta sample_data/genome.fa \
    --output results.csv
```

Example output:

```text
✅ Analysis complete!
Results written to: results.csv
```

---

## 📊 Output

The toolkit exports a CSV file containing:

| Gene ID | Chromosome | Length | GC % | AT % |
|---------|------------|--------|------|------|
| AT1G01010 | Chr1 | 21 | 52.38 | 47.62 |
| AT1G01020 | Chr1 | 31 | 48.39 | 51.61 |
| AT2G01030 | Chr2 | 31 | 51.61 | 48.39 |

---

## 🛠 Technologies Used

- Python 3.12
- Biopython
- Typer
- NumPy
- CSV
- Object-Oriented Programming (OOP)

---

## 📌 Roadmap

Future improvements include:

- Unit testing with Pytest
- GitHub Actions CI/CD
- Gene length distribution analysis
- Chromosome-wise genome statistics
- GC content visualization
- Support for large genome datasets
- PyPI package release

---

## 🤝 Contributing

Contributions are welcome!

If you'd like to improve the project:

1. Fork the repository
2. Create a new feature branch
3. Commit your changes
4. Open a Pull Request

---

## 📄 License

This project is licensed under the MIT License.

---

## 👩‍💻 Author

**Srishti Singh**

B.Tech Biotechnology (Bioinformatics)

Aspiring Bioinformatician | Computational Biology | Genomics | Python

GitHub: https://github.com/srishtisingh03

---

## ⭐ Support

If you found this project useful, consider giving it a ⭐ on GitHub.
