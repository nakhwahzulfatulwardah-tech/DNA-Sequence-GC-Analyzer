import csv
import os


def export_to_csv(records, output_file="outputs/results.csv"):
    """
    Mengekspor hasil analisis ke file CSV.
    """

    # Membuat folder output jika belum ada
    os.makedirs(os.path.dirname(output_file), exist_ok=True)

    with open(output_file, mode="w", newline="", encoding="utf-8") as file:

        writer = csv.writer(file)

        # Header CSV
        writer.writerow([
            "ID",
            "Length",
            "A",
            "T",
            "G",
            "C",
            "GC_Content"
        ])

        for record in records:

            writer.writerow([
                record["id"],
                record["length"],
                record["count"]["A"],
                record["count"]["T"],
                record["count"]["G"],
                record["count"]["C"],
                record["gc_content"]
            ])

    return output_file