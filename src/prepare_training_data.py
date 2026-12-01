"""
prepare_training_data.py
------------------------
Execution script for multimodal preprocessing and feature reduction.
Enforces strict leakage-free protocol:
- Stratified train-test split (80/20) at patient level based on survival event (OS).
- All parameter fitting (missingness masks, imputation medians, scaling means/stds, PCA loadings)
  is performed strictly on the training partition.
- Exports preprocessed datasets and metadata to data/processed/.
"""

import json
import os
import sys
from typing import Dict, Any

# Ensure project root is in sys.path
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

import numpy as np
import pandas as pd
from sklearn.model_selection import train_test_split

from src.preprocessing import MultimodalPreprocessor


def run_pipeline(
    dataset_path: str = "data/processed/multimodal_dataset.csv",
    test_size: float = 0.20,
    random_state: int = 42,
    max_missing_pct: float = 0.20,
    variance_threshold: float = 0.0,
    mri_pca_variance: float = 0.80,
    immune_pca_variance: float = 0.80,
    output_dir: str = "data/processed"
) -> Dict[str, Any]:
    """
    Execute the leakage-free preprocessing and feature reduction pipeline.
    """
    print(f"Loading multimodal dataset from {dataset_path}...")
    df = pd.read_csv(dataset_path)
    print(f"Total cohort size: {len(df)} patients, {len(df.columns)} total columns.")

    # 1. Stratified patient-level split (stratified by OS event status)
    train_idx, test_idx = train_test_split(
        range(len(df)),
        test_size=test_size,
        random_state=random_state,
        stratify=df["OS"]
    )
    train_df = df.iloc[train_idx].reset_index(drop=True)
    test_df = df.iloc[test_idx].reset_index(drop=True)

    print(f"Stratified Split: {len(train_df)} Train patients, {len(test_df)} Test patients.")
    print(f"Train OS events: {train_df['OS'].value_counts().to_dict()}")
    print(f"Test OS events:  {test_df['OS'].value_counts().to_dict()}")

    # 2. Instantiate preprocessor
    preprocessor = MultimodalPreprocessor(
        max_missing_pct=max_missing_pct,
        variance_threshold=variance_threshold,
        mri_pca_variance=mri_pca_variance,
        immune_pca_variance=immune_pca_variance
    )

    # 3. Fit STRICTLY on training split
    print("\nFitting preprocessor strictly on training split...")
    preprocessor.fit(train_df)

    # 4. Transform train and test splits
    print("Transforming training split...")
    train_preprocessed = preprocessor.transform(train_df)
    print("Transforming test split...")
    test_preprocessed = preprocessor.transform(test_df)

    # 5. Extract PCA loadings
    mri_loadings, immune_loadings = preprocessor.get_pca_loadings()

    # 6. Save preprocessed datasets and metadata
    os.makedirs(output_dir, exist_ok=True)
    train_out_path = os.path.join(output_dir, "train_preprocessed.csv")
    test_out_path = os.path.join(output_dir, "test_preprocessed.csv")
    metadata_out_path = os.path.join(output_dir, "preprocessing_metadata.json")
    mri_loadings_path = os.path.join(output_dir, "pca_mri_components.csv")
    immune_loadings_path = os.path.join(output_dir, "pca_immune_components.csv")

    train_preprocessed.to_csv(train_out_path, index=False)
    test_preprocessed.to_csv(test_out_path, index=False)
    mri_loadings.to_csv(mri_loadings_path)
    immune_loadings.to_csv(immune_loadings_path)

    # Compile comprehensive metadata
    meta = {
        **preprocessor.metadata_,
        "train_patient_ids": train_df["patient_id"].tolist(),
        "test_patient_ids": test_df["patient_id"].tolist(),
        "train_preprocessed_shape": list(train_preprocessed.shape),
        "test_preprocessed_shape": list(test_preprocessed.shape),
        "final_feature_columns": train_preprocessed.columns.tolist(),
        "random_state": random_state,
        "test_size": test_size,
    }

    with open(metadata_out_path, "w") as f:
        json.dump(meta, f, indent=2)

    print(f"\nSaved artifacts to {output_dir}:")
    print(f"  - {train_out_path} {train_preprocessed.shape}")
    print(f"  - {test_out_path} {test_preprocessed.shape}")
    print(f"  - {metadata_out_path}")
    print(f"  - {mri_loadings_path}")
    print(f"  - {immune_loadings_path}")

    # Summary report
    print("\n" + "=" * 60)
    print("PREPROCESSING & FEATURE REDUCTION REPORT")
    print("=" * 60)
    print(f"Total cohort patients: {len(df)} (Train: {len(train_df)}, Test: {len(test_df)})")
    print(f"MRI features before filtering: {meta['mri_features_before_filtering']}")
    print(f"MRI features removed due to missingness (> {max_missing_pct*100:.0f}%): {meta['mri_features_removed_missingness']}")
    print(f"MRI features remaining: {meta['mri_features_retained_missingness']}")
    print(f"Number of MRI PCA components: {meta['num_mri_pca_components']} (Cumulative variance: {meta['mri_pca_cumulative_variance']*100:.2f}%)")
    print(f"Number of immune PCA components: {meta['num_immune_pca_components']} (Cumulative variance: {meta['immune_pca_cumulative_variance']*100:.2f}%)")
    print(f"Curated immune gene features preserved: {meta['immune_features_retained_variance']}")
    print(f"Final feature dimensions:")
    print(f"  - Train matrix: {train_preprocessed.shape[0]} patients x {train_preprocessed.shape[1]} columns")
    print(f"  - Test matrix:  {test_preprocessed.shape[0]} patients x {test_preprocessed.shape[1]} columns")
    print(f"  - Column breakdown: 1 patient_id + 2 survival targets (OS, OS.time) + "
          f"{meta['num_mri_pca_components']} MRI PCs + {meta['num_immune_pca_components']} Immune PCs + "
          f"{meta['immune_features_retained_variance']} Scaled Immune Genes")
    print("=" * 60)

    return meta


if __name__ == "__main__":
    run_pipeline()
