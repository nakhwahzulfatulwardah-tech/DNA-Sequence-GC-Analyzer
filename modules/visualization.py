
import os
import matplotlib.pyplot as plt


def create_gc_plot(
    records,
    output_file="static/gc_content_plot.png"
):
    

    # Membuat folder output jika belum ada
    os.makedirs(os.path.dirname(output_file), exist_ok=True)

    sequence_names = [
        record["id"]
        for record in records
    ]

    gc_values = [
        record["gc_content"]
        for record in records
    ]

    plt.figure(figsize=(12, 6))

    plt.bar(
    sequence_names,
    gc_values,
    color="skyblue",
    edgecolor="black"
)

    plt.title("GC Content per Sequence")
    plt.xlabel("Sequence")
    plt.ylabel("GC Content (%)")

    plt.xticks(rotation=45, ha="right")

    plt.grid(
    axis="y",
    linestyle="--",
    alpha=0.5
)
    
    plt.tight_layout()

    plt.savefig(output_file)

    plt.close()

    return output_file