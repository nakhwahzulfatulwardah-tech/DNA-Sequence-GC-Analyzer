def sort_by_gc(records, descending=True):
    
    return sorted(
        records,
        key=lambda record: record["gc_content"],
        reverse=descending
    )


def get_top_three(records):

    sorted_records = sort_by_gc(records)

    return sorted_records[:3]


def get_summary_stats(records):
    
    total_sequences = len(records)

    average_gc = round(
        sum(record["gc_content"] for record in records)
        / total_sequences,
        2
    )

    highest_record = max(
        records,
        key=lambda record: record["gc_content"]
    )

    return {
        "total_sequences": total_sequences,
        "average_gc": average_gc,
        "highest_gc": highest_record["gc_content"],
        "top_sequence": highest_record["id"]
    }