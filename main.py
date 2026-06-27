from modules.parser import parse_file
from modules.analysis import analyze_sequences
from modules.ranking import (
    get_summary_stats,
    get_top_three
)
from modules.exporter import export_to_csv
from modules.visualization import create_gc_plot

records = parse_file("/home/nakhwah/Documents/Ngoding/STRUKDATBIF/bioseq_analyzer/rbcl_dataset.fasta")

analyzed_records = analyze_sequences(records)

# Summary
summary = get_summary_stats(analyzed_records)

print("\n===== SUMMARY =====")
print(f"Total Sequence : {summary['total_sequences']}")
print(f"Average GC     : {summary['average_gc']}%")
print(f"Highest GC     : {summary['highest_gc']}%")
print(f"Top Sequence   : {summary['top_sequence']}")

# Top 3
top_three = get_top_three(analyzed_records)

print("\n===== TOP 3 GC CONTENT =====")

for i, record in enumerate(top_three, start=1):
    print(
        f"{i}. {record['id']} "
        f"({record['gc_content']}%)"
    )

# Export CSV
csv_file = export_to_csv(analyzed_records)

print(f"\nCSV berhasil disimpan ke: {csv_file}")

plot_file = create_gc_plot(analyzed_records)

print(f"Grafik berhasil disimpan ke: {plot_file}")