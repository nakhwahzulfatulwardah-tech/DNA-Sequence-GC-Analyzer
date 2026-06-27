from pathlib import Path


def read_fasta(filepath):

    records = []
    current_id = None
    current_sequence = []

    with open(filepath, "r") as file:
        for line in file:
            line = line.strip()

            if not line:
                continue

            if line.startswith(">"):
                # simpan sequence sebelumnya
                if current_id is not None:
                    records.append({
                        "id": current_id,
                        "sequence": "".join(current_sequence)
                    })

                current_id = line[1:].strip()
                current_sequence = []

            else:
                current_sequence.append(line)

        # simpan sequence terakhir
        if current_id is not None:
            records.append({
                "id": current_id,
                "sequence": "".join(current_sequence)
            })

    return records


def read_fastq(filepath):
    
    records = []

    with open(filepath, "r") as file:
        while True:
            header = file.readline().strip()

            if not header:
                break

            sequence = file.readline().strip()
            file.readline()  # "+"
            file.readline()  # quality score

            records.append({
                "id": header[1:].strip(),
                "sequence": sequence
            })

    return records


def parse_file(filepath):
    
    ext = Path(filepath).suffix.lower()

    fasta_extensions = [".fasta", ".fa", ".fna"]
    fastq_extensions = [".fastq", ".fq"]

    if ext in fasta_extensions:
        return read_fasta(filepath)

    elif ext in fastq_extensions:
        return read_fastq(filepath)

    else:
        raise ValueError(
            f"Format file tidak didukung: {ext}"
        )