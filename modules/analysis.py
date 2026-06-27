def count_nucleotides(sequence):
    
    counts = {
        "A": 0,
        "T": 0,
        "G": 0,
        "C": 0
    }

    for nucleotide in sequence.upper():
        if nucleotide in counts:
            counts[nucleotide] += 1

    return counts


def calculate_gc_content(counts):

    total = sum(counts.values())

    if total == 0:
        return 0

    gc = counts["G"] + counts["C"]

    return round((gc / total) * 100, 2)


def analyze_sequences(records):
  
    analyzed_records = []

    for record in records:

        sequence = record["sequence"]

        counts = count_nucleotides(sequence)

        analyzed_record = {
            "id": record["id"],
            "sequence": sequence,
            "length": len(sequence),
            "count": counts,
            "gc_content": calculate_gc_content(counts)
        }

        analyzed_records.append(analyzed_record)

    return analyzed_records