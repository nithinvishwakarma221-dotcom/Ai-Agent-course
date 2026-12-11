
"""
Convert disease.csv into a text database for a healthcare RAG system.
Each disease becomes one formatted text document.
"""

import pandas as pd
from pathlib import Path


def create_disease_text_database(csv_path, output_path):

    csv_file = Path(csv_path)
    output_file = Path(output_path)

    # Check CSV file
    if not csv_file.exists():
        raise FileNotFoundError(
            f"CSV file not found: {csv_file}\n"
            "Make sure disease.csv is inside the data folder."
        )

    # Read CSV (utf-8-sig also handles Excel CSV files with BOM)
    df = pd.read_csv(csv_file, encoding="utf-8-sig")

    # Clean column names
    df.columns = df.columns.str.strip()

    print("\nCSV columns found:")
    print(df.columns.tolist())

    # Required columns
    required_columns = [
        "disease",
        "category",
        "symptoms",
        "causes_and_risk_factors",
        "general_remedies_or_treatment",
        "precautions",
        "emergency_warning_signs",
        "medical_safety_note"
    ]

    # Check missing columns
    missing = [
        column for column in required_columns
        if column not in df.columns
    ]

    if missing:
        raise ValueError(
            f"\nMissing columns: {missing}\n"
            f"Columns available in your CSV: {df.columns.tolist()}"
        )

    documents = []

    # Convert each row into a document
    for _, row in df.iterrows():

        document = f"""
Disease: {row['disease']}

Category: {row['category']}

Symptoms:
{row['symptoms']}

Causes and Risk Factors:
{row['causes_and_risk_factors']}

General Remedies or Treatment:
{row['general_remedies_or_treatment']}

Precautions:
{row['precautions']}

Emergency Warning Signs:
{row['emergency_warning_signs']}

Medical Safety Note:
{row['medical_safety_note']}
"""

        documents.append(document.strip())

    # Create output folder
    output_file.parent.mkdir(parents=True, exist_ok=True)

    # Save documents
    with open(output_file, "w", encoding="utf-8") as file:

        file.write("\n\n---\n\n".join(documents))

    print("\nMedical text database created successfully!")
    print(f"Input CSV: {csv_file}")
    print(f"Output TXT: {output_file}")
    print(f"Total diseases processed: {len(documents)}")

    return len(documents)


if __name__ == "__main__":

    # Project root directory
    project_dir = Path(__file__).resolve().parent.parent

    # Input and output paths
    csv_path = project_dir / "data" / "disease.csv"
    output_path = project_dir / "data" / "disease_database.txt"

    # Execute conversion
    create_disease_text_database(
        csv_path,
        output_path
    )
