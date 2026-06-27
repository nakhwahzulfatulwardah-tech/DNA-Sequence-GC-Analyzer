from flask import Flask, render_template, request
from flask import send_file
from modules.parser import parse_file
from modules.analysis import analyze_sequences
from modules.visualization import create_gc_plot
from modules.ranking import (
    get_summary_stats,
    get_top_three
)
from modules.exporter import export_to_csv

app = Flask(__name__)

ALLOWED_EXTENSIONS = {
    "fasta",
    "fa",
    "fastq",
    "fq"
}

def allowed_file(filename):

    return (
        "." in filename
        and
        filename.rsplit(".", 1)[1].lower()
        in ALLOWED_EXTENSIONS
    )


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/analyze", methods=["POST"])
def analyze():

    if "sequence_file" not in request.files:
        return "<h2>Error: Tidak ada file yang dipilih</h2>"

    uploaded_file = request.files["sequence_file"]

    if uploaded_file.filename == "":
        return "<h2>Error: Tidak ada file yang dipilih</h2>"

    if not allowed_file(uploaded_file.filename):
        return "<h2>Error: File harus FASTA atau FASTQ</h2>"

    file_path = f"uploads/{uploaded_file.filename}"

    uploaded_file.save(file_path)

    records = parse_file(file_path)

    analyzed_records = analyze_sequences(records)

    summary = get_summary_stats(analyzed_records)

    top_three = get_top_three(analyzed_records)

    export_to_csv(
         analyzed_records,
         "outputs/results.csv"
)

    plot_file = create_gc_plot(analyzed_records)

    return render_template(
        "result.html",
        filename=uploaded_file.filename,
        summary=summary,
        top_three=top_three,
        records=analyzed_records,
        plot_file="gc_content_plot.png"
    )

@app.route("/download")

def download():

    return send_file(
        "outputs/results.csv",
        as_attachment=True
    )

if __name__ == "__main__":
    app.run(debug=True)