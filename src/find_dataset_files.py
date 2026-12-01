"""
find_dataset_files.py
---------------------
Recursively inspects the dataset directory (data/raw/MRI/) to discover all
metadata and feature files (.csv, .tsv, .xlsx, .txt, .json).

For every CSV/TSV file, it extracts:
- Full and relative file paths
- File size (bytes and human-readable)
- Row and column counts (without loading large files completely into memory)
- First 5 column names
- Radiomic feature presence heuristic
- Patient / Subject ID column detection and patient counts

Outputs:
- results/tables/dataset_file_inventory.csv
- Console report identifying the recommended radiomics file
"""

import os
import csv
import sys
from pathlib import Path
from typing import Dict, List, Optional, Tuple, Any

# Target file extensions
TARGET_EXTENSIONS = {".csv", ".tsv", ".xlsx", ".txt", ".json"}

# Target keywords to check in filenames / paths
TARGET_KEYWORDS = [
    "radiomic",
    "radiomics",
    "feature",
    "features",
    "radiology",
    "clinical",
    "subject",
    "patient",
    "tcga",
]

# Radiomic feature keyword indicators in column names
RADIOMIC_INDICATORS = [
    "volume", "shape", "surface", "glcm", "glrlm", "glszm", "gldm", "ngtdm",
    "firstorder", "intensity", "kurtosis", "skewness", "entropy", "wavelet",
    "energy", "compactness", "sphericity", "tgm", "glistr", "flair", "t1", "t2", "t1gd"
]

# Patient identifier column indicators
PATIENT_ID_INDICATORS = [
    "patient_id", "patientid", "subject_id", "subjectid", "case_id", "caseid",
    "id", "tcga_id", "bcr_patient_barcode", "brats_id"
]


def format_file_size(size_bytes: int) -> str:
    """Format file size in human-readable units."""
    for unit in ["B", "KB", "MB", "GB"]:
        if size_bytes < 1024.0:
            return f"{size_bytes:.2f} {unit}"
        size_bytes /= 1024.0
    return f"{size_bytes:.2f} TB"


def check_keyword_matches(path_str: str) -> List[str]:
    """Find which target keywords appear in the path or filename (case-insensitive)."""
    path_lower = path_str.lower()
    return [kw for kw in TARGET_KEYWORDS if kw in path_lower]


def inspect_csv_tsv_stream(file_path: Path, delimiter: str = ",") -> Dict[str, Any]:
    """
    Inspect a CSV or TSV file line-by-line / chunked without loading whole file into memory.
    """
    row_count = 0
    header: List[str] = []
    patient_col_candidate: Optional[str] = None
    patient_col_idx: Optional[int] = None
    patient_ids = set()
    sample_first_row: List[str] = []

    with open(file_path, "r", encoding="utf-8", errors="replace") as f:
        reader = csv.reader(f, delimiter=delimiter)
        try:
            header = next(reader)
        except StopIteration:
            return {
                "num_rows": 0,
                "num_columns": 0,
                "first_5_columns": [],
                "contains_radiomics": False,
                "contains_patient_id": False,
                "patient_id_column": "None",
                "num_patients": 0,
                "num_features": 0,
            }

        header_clean = [col.strip() for col in header]

        # Identify candidate patient ID column
        for idx, col in enumerate(header_clean):
            col_lower = col.lower()
            if any(cand == col_lower or col_lower in cand for cand in PATIENT_ID_INDICATORS):
                patient_col_candidate = col
                patient_col_idx = idx
                break

        # If not found by exact indicator, check if first column name is 'ID' or similar
        if patient_col_candidate is None and len(header_clean) > 0:
            if header_clean[0].lower() in ["id", "case", "subject", "patient"]:
                patient_col_candidate = header_clean[0]
                patient_col_idx = 0

        # Stream remaining rows to count and collect patient IDs
        for row in reader:
            if not row:
                continue
            row_count += 1
            if row_count == 1:
                sample_first_row = row
            if patient_col_idx is not None and len(row) > patient_col_idx:
                patient_ids.add(row[patient_col_idx].strip())

    # Heuristic: Check if columns contain radiomic features
    header_lower_str = " ".join([c.lower() for c in header_clean])
    radiomic_match_count = sum(1 for ind in RADIOMIC_INDICATORS if ind in header_lower_str)
    # Also if large number of numeric columns (> 20) with volume/intensity/texture features
    contains_radiomics = radiomic_match_count >= 2 or len(header_clean) > 50

    # Non-feature columns typically include ID, Date, Subject, Patient, Diagnosis
    non_feature_keywords = ["id", "date", "time", "patient", "subject", "label", "target", "class"]
    non_feature_cols = [
        col for col in header_clean
        if any(kw == col.lower() or col.lower().startswith(kw + "_") for kw in non_feature_keywords)
    ]
    num_features = max(0, len(header_clean) - len(non_feature_cols)) if contains_radiomics else 0

    return {
        "num_rows": row_count,
        "num_columns": len(header_clean),
        "first_5_columns": header_clean[:5],
        "contains_radiomics": contains_radiomics,
        "contains_patient_id": patient_col_candidate is not None,
        "patient_id_column": patient_col_candidate or "None",
        "num_patients": len(patient_ids) if patient_col_candidate else 0,
        "num_features": num_features,
    }


def scan_dataset_directory(
    root_dir: str,
    project_root: str
) -> List[Dict[str, Any]]:
    """Recursively search for target metadata and feature files."""
    results: List[Dict[str, Any]] = []
    root_path = Path(root_dir)

    if not root_path.exists():
        print(f"[ERROR] Root path does not exist: {root_dir}")
        return results

    for current_root, _, files in os.walk(root_path):
        for file in sorted(files):
            ext = os.path.splitext(file)[1].lower()
            if ext in TARGET_EXTENSIONS:
                full_path = Path(current_root) / file
                rel_path = full_path.relative_to(project_root)
                file_size = full_path.stat().st_size
                keyword_matches = check_keyword_matches(str(full_path))

                entry: Dict[str, Any] = {
                    "full_path": str(full_path.resolve()),
                    "relative_path": str(rel_path).replace("\\", "/"),
                    "file_name": file,
                    "file_extension": ext,
                    "file_size_bytes": file_size,
                    "file_size_formatted": format_file_size(file_size),
                    "matched_keywords": "; ".join(keyword_matches),
                    "num_rows": "N/A",
                    "num_columns": "N/A",
                    "first_5_columns": "N/A",
                    "contains_radiomic_features": False,
                    "contains_patient_ids": False,
                    "patient_id_column": "None",
                    "num_patients": "N/A",
                    "num_features": "N/A",
                }

                if ext in {".csv", ".tsv"}:
                    delimiter = "\t" if ext == ".tsv" else ","
                    csv_info = inspect_csv_tsv_stream(full_path, delimiter=delimiter)
                    entry.update({
                        "num_rows": csv_info["num_rows"],
                        "num_columns": csv_info["num_columns"],
                        "first_5_columns": " | ".join(csv_info["first_5_columns"]),
                        "contains_radiomic_features": csv_info["contains_radiomics"],
                        "contains_patient_ids": csv_info["contains_patient_id"],
                        "patient_id_column": csv_info["patient_id_column"],
                        "num_patients": csv_info["num_patients"],
                        "num_features": csv_info["num_features"],
                    })

                results.append(entry)

    return results


def save_inventory_csv(inventory: List[Dict[str, Any]], output_file: Path) -> None:
    """Save the inventory to CSV."""
    output_file.parent.mkdir(parents=True, exist_ok=True)
    if not inventory:
        fieldnames = [
            "file_name", "relative_path", "full_path", "file_extension",
            "file_size_bytes", "file_size_formatted", "matched_keywords",
            "num_rows", "num_columns", "first_5_columns",
            "contains_radiomic_features", "contains_patient_ids",
            "patient_id_column", "num_patients", "num_features"
        ]
        with open(output_file, "w", newline="", encoding="utf-8") as f:
            writer = csv.DictWriter(f, fieldnames=fieldnames)
            writer.writeheader()
        return

    fieldnames = list(inventory[0].keys())
    with open(output_file, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(inventory)


def main() -> None:
    project_root = Path(__file__).resolve().parent.parent
    target_scan_dir = project_root / "data" / "raw" / "MRI"
    output_inventory_path = project_root / "results" / "tables" / "dataset_file_inventory.csv"

    print("=" * 80)
    print("BraTS-TCGA-GBM Dataset File Discovery & Inspection")
    print(f"Scanning target directory: {target_scan_dir}")
    print("=" * 80)

    inventory = scan_dataset_directory(str(target_scan_dir), str(project_root))
    print(f"[INFO] Discovered {len(inventory)} matching file(s) (.csv, .tsv, .xlsx, .txt, .json).")

    save_inventory_csv(inventory, output_inventory_path)
    print(f"[INFO] Inventory successfully written to: {output_inventory_path.relative_to(project_root)}")

    # Identify recommended radiomics file
    radiomics_candidates = [
        item for item in inventory
        if item.get("contains_radiomic_features") is True and item.get("contains_patient_ids") is True
    ]

    print("\n" + "=" * 80)
    print("DISCOVERY SUMMARY")
    print("=" * 80)

    for item in inventory:
        print(f"File: {item['file_name']}")
        print(f"  Path: {item['relative_path']}")
        print(f"  Size: {item['file_size_formatted']} ({item['file_size_bytes']} bytes)")
        print(f"  Rows: {item['num_rows']}")
        print(f"  Columns: {item['num_columns']}")
        print(f"  First 5 Columns: {item['first_5_columns']}")
        print(f"  Contains Radiomics: {item['contains_radiomic_features']}")
        print(f"  Contains Patient IDs: {item['contains_patient_ids']} (Column: '{item['patient_id_column']}')")
        print(f"  Unique Patients: {item['num_patients']}")
        print(f"  Extracted Features: {item['num_features']}")
        print(f"  Matched Keywords: {item['matched_keywords']}")
        print("-" * 80)

    if radiomics_candidates:
        best_candidate = radiomics_candidates[0]
        rec_path = best_candidate["full_path"]
        rec_patient_col = best_candidate["patient_id_column"]
        rec_num_patients = best_candidate["num_patients"]
        rec_num_features = best_candidate["num_features"]
    else:
        rec_path = "None found"
        rec_patient_col = "N/A"
        rec_num_patients = 0
        rec_num_features = 0

    print("\n" + "=" * 80)
    print("RECOMMENDED RADIOMICS FILE:")
    print(rec_path)
    print("\nPATIENT ID COLUMN:")
    print(rec_patient_col)
    print("\nNUMBER OF PATIENTS:")
    print(rec_num_patients)
    print("\nNUMBER OF FEATURES:")
    print(rec_num_features)
    print("=" * 80)


if __name__ == "__main__":
    main()
