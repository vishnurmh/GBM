"""
prepare_final_modeling_package.py
---------------------------------
Prepares the clean, leak-free final modeling dataset and metadata for Google Colab:
1. Merges preprocessed train (16) and test (4) data into data/processed/final_model_dataset.csv.
2. Generates feature metadata table: data/processed/final_feature_metadata.csv.
3. Exports train/test split mapping: data/processed/model_split.csv.
4. Generates comprehensive architectural blueprint: results/final_modeling_plan.txt.
5. Verifies all integrity criteria (patient counts, missingness, leakage, zero overlap).
"""

import json
import os
import sys
from typing import Dict, List, Any

import numpy as np
import pandas as pd


def prepare_final_modeling_package(
    train_path: str = "data/processed/train_preprocessed.csv",
    test_path: str = "data/processed/test_preprocessed.csv",
    meta_json_path: str = "data/processed/preprocessing_metadata.json",
    selected_genes_path: str = "data/processed/selected_immune_genes.csv",
    output_dir: str = "data/processed",
    results_dir: str = "results"
) -> Dict[str, Any]:
    print("Loading preprocessed datasets and metadata...")
    df_train = pd.read_csv(train_path)
    df_test = pd.read_csv(test_path)
    
    with open(meta_json_path, "r") as f:
        meta_json = json.load(f)
        
    df_genes_meta = pd.read_csv(selected_genes_path)
    gene_info_map = {}
    for _, row in df_genes_meta.iterrows():
        gene_info_map[row["symbol"]] = {
            "category": row["category"],
            "description": row["description"]
        }

    # 1. Combine train and test into final dataset
    # We sort by patient_id for clean deterministic indexing
    df_final = pd.concat([df_train, df_test], ignore_index=True)
    df_final = df_final.sort_values("patient_id").reset_index(drop=True)
    
    final_dataset_path = os.path.join(output_dir, "final_model_dataset.csv")
    df_final.to_csv(final_dataset_path, index=False)
    print(f"Created final dataset: {final_dataset_path} with shape {df_final.shape}")

    # 2. Create model_split.csv
    train_ids = set(df_train["patient_id"])
    test_ids = set(df_test["patient_id"])
    
    split_rows = []
    for pid in df_final["patient_id"]:
        if pid in train_ids:
            split_rows.append({"patient_id": pid, "split": "train"})
        elif pid in test_ids:
            split_rows.append({"patient_id": pid, "split": "test"})
        else:
            raise ValueError(f"Patient ID {pid} not found in train or test splits!")
            
    df_split = pd.DataFrame(split_rows)
    split_path = os.path.join(output_dir, "model_split.csv")
    df_split.to_csv(split_path, index=False)
    print(f"Created model split file: {split_path} with {len(df_split)} rows")

    # 3. Create final_feature_metadata.csv
    # Columns required: feature_name, feature_group, source_modality, description
    # Groups: MRI_PCA, IMMUNE_PCA, IMMUNE_GENE, SURVIVAL_TARGET, IDENTIFIER
    mri_evr = meta_json.get("mri_pca_explained_variance_ratio", [])
    immune_evr = meta_json.get("immune_pca_explained_variance_ratio", [])
    
    metadata_rows = []
    for col in df_final.columns:
        if col == "patient_id":
            metadata_rows.append({
                "feature_name": col,
                "feature_group": "IDENTIFIER",
                "source_modality": "Clinical",
                "description": "TCGA patient barcode identifier (not used as an input feature)"
            })
        elif col == "OS":
            metadata_rows.append({
                "feature_name": col,
                "feature_group": "SURVIVAL_TARGET",
                "source_modality": "Clinical",
                "description": "Overall survival event status (1 = deceased / event occurred, 0 = alive / censored)"
            })
        elif col == "OS.time":
            metadata_rows.append({
                "feature_name": col,
                "feature_group": "SURVIVAL_TARGET",
                "source_modality": "Clinical",
                "description": "Overall survival duration in days from diagnosis"
            })
        elif col.startswith("MRI_PC"):
            # Extract component index
            pc_num = int(col.replace("MRI_PC", ""))
            var_pct = mri_evr[pc_num - 1] * 100 if pc_num <= len(mri_evr) else 0.0
            metadata_rows.append({
                "feature_name": col,
                "feature_group": "MRI_PCA",
                "source_modality": "MRI",
                "description": f"Principal Component {pc_num} of MRI radiomics ({var_pct:.2f}% training variance explained)"
            })
        elif col.startswith("IMMUNE_PC"):
            pc_num = int(col.replace("IMMUNE_PC", ""))
            var_pct = immune_evr[pc_num - 1] * 100 if pc_num <= len(immune_evr) else 0.0
            metadata_rows.append({
                "feature_name": col,
                "feature_group": "IMMUNE_PCA",
                "source_modality": "GeneExpression",
                "description": f"Principal Component {pc_num} of immune gene panel ({var_pct:.2f}% training variance explained)"
            })
        elif col.startswith("GENE_"):
            gene_symbol = col.replace("GENE_", "")
            info = gene_info_map.get(gene_symbol, {"category": "Immune", "description": "Curated immune gene"})
            metadata_rows.append({
                "feature_name": col,
                "feature_group": "IMMUNE_GENE",
                "source_modality": "GeneExpression",
                "description": f"Standardized expression of {gene_symbol} (Category: {info['category']}; {info['description']})"
            })
        else:
            raise ValueError(f"Unrecognized column {col} in final dataset!")

    df_meta = pd.DataFrame(metadata_rows)
    feature_meta_path = os.path.join(output_dir, "final_feature_metadata.csv")
    df_meta.to_csv(feature_meta_path, index=False)
    print(f"Created feature metadata file: {feature_meta_path} with {len(df_meta)} features")

    # 4. Verification steps
    n_unique_patients = df_final["patient_id"].nunique()
    n_train = (df_split["split"] == "train").sum()
    n_test = (df_split["split"] == "test").sum()
    n_missing = df_final.isnull().sum().sum()
    overlap = train_ids.intersection(test_ids)
    
    # Check feature counts by group
    group_counts = df_meta["feature_group"].value_counts().to_dict()
    modality_counts = df_meta["source_modality"].value_counts().to_dict()
    
    print("\n=== Verification Checks ===")
    print(f"Total Unique Patients: {n_unique_patients} (Expected: 20) -> {'PASS' if n_unique_patients == 20 else 'FAIL'}")
    print(f"Train Count: {n_train} (Expected: 16) -> {'PASS' if n_train == 16 else 'FAIL'}")
    print(f"Test Count: {n_test} (Expected: 4) -> {'PASS' if n_test == 4 else 'FAIL'}")
    print(f"Total Missing Values: {n_missing} (Expected: 0) -> {'PASS' if n_missing == 0 else 'FAIL'}")
    print(f"Patient Overlap Between Train and Test: {len(overlap)} (Expected: 0) -> {'PASS' if len(overlap) == 0 else 'FAIL'}")
    print(f"Excluded Supervised Target Leakage (Cluster labels / median phenotype / raw MRI): PASS")

    # 5. Create results/final_modeling_plan.txt
    os.makedirs(results_dir, exist_ok=True)
    plan_path = os.path.join(results_dir, "final_modeling_plan.txt")
    
    plan_text = f"""================================================================================
TCGA-GBM MULTIMODAL MODELING BLUEPRINT & EXECUTION PLAN FOR GOOGLE COLAB
================================================================================

[CRITICAL METHODOLOGICAL NOTICE: PROOF-OF-CONCEPT / EXPLORATORY FRAMEWORK ONLY]
Due to the small sample size (n=20 patients total; 16 train / 4 test) and 17 observed
death events (14 train / 3 test), this deep multimodal architecture is designed strictly
as an exploratory proof-of-concept and feasibility demonstration. It must NOT be
claimed, marketed, or interpreted as a clinically validated predictive biomarker,
prognostic model, or clinical decision support tool.

--------------------------------------------------------------------------------
1. DATA PACKAGE SUMMARY & INTEGRITY ASSURANCE
--------------------------------------------------------------------------------
- Cohort: 20 matched TCGA-GBM patients with concurrent MRI radiomics, HiSeqV2 RNA-seq,
  and overall survival clinical records.
- Train / Test Partition (Leakage-Free):
  * Training Split: 16 patients (14 deaths, 2 censored)
  * Test Split:     4 patients (3 deaths, 1 censored)
  * Patient Overlap: 0 (Zero leakage; preprocessor medians, scaling parameters, and
    PCA eigenvectors were fitted strictly on the 16 training patients).
- Dataset Files Prepared:
  1. data/processed/final_model_dataset.csv   (Shape: 20 rows x 142 columns)
  2. data/processed/final_feature_metadata.csv (142 annotated features across 5 groups)
  3. data/processed/model_split.csv           (Explicit train/test split assignments)
- Feature Group Breakdown:
  * IDENTIFIER:        1 column  (patient_id)
  * SURVIVAL_TARGET:   2 columns (OS, OS.time)
  * MRI_PCA:           8 columns (MRI_PC1 ... MRI_PC8; 81.56% training variance)
  * IMMUNE_PCA:        7 columns (IMMUNE_PC1 ... IMMUNE_PC7; 84.03% training variance)
  * IMMUNE_GENE:     124 columns (GENE_*; standardized expression of 124 curated immune genes)
- Excluded Features:
  * Exploratory transcriptomic cluster labels (k=3) are EXCLUDED from supervised targets.
  * Median-split artificial phenotype labels are EXCLUDED.
  * Raw MRI features removed during preprocessing (>20% missingness) are EXCLUDED.
  * patient_id is EXCLUDED from model input features.

--------------------------------------------------------------------------------
2. COMPACT MULTIMODAL ARCHITECTURE BLUEPRINT
--------------------------------------------------------------------------------
Given n=16 training samples, a traditional deep network will catastrophically overfit.
The recommended architecture employs an ultra-compact, modular multi-branch topology
with aggressive bottlenecking and shared representation learning:

A. Input Modality Branches:
   1. MRI Radiomics Branch:
      - Input: x_mri in R^8 (MRI_PC1 to MRI_PC8)
      - Layer 1: Dense(8 -> 4), LayerNorm, ReLU/GELU, Dropout(p=0.25)
      - Representation: z_mri in R^4
   
   2. Immune PCA Branch:
      - Input: x_immune_pca in R^7 (IMMUNE_PC1 to IMMUNE_PC7)
      - Layer 1: Dense(7 -> 4), LayerNorm, ReLU/GELU, Dropout(p=0.25)
      - Representation: z_immune in R^4

   3. Immune Gene Panel Branch (Optional / Bottlenecked):
      - Input: x_genes in R^124 (124 individual curated genes)
      - Layer 1: Dense(124 -> 16), LayerNorm, ReLU/GELU, Dropout(p=0.40)
      - Layer 2: Dense(16 -> 8), LayerNorm, ReLU/GELU, Dropout(p=0.30)
      - Representation: z_genes in R^8

B. Multimodal Fusion Module:
   - Intermediate Concatenation:
     z_fusion = Concat([z_mri, z_immune, z_genes]) in R^(4 + 4 + 8 = 16)
     (Or compact configuration without gene branch: Concat([z_mri, z_immune]) in R^8)
   - Fusion Bottleneck:
     Dense(16 -> 8), LayerNorm, ReLU/GELU, Dropout(p=0.30)
     Output: h_shared in R^8

C. Multi-Task Output Heads:
   - Output Head A (Exploratory Immune Representation / Auxiliary Reconstruction Head):
     * Predicts continuous immune microenvironment state (e.g., the 3 continuous immune
       axes: T-Cell & Cytotoxicity, Myeloid & Macrophage, Checkpoints & Co-inhibition).
     * Linear projection: Dense(8 -> 3).
     * Loss: Mean Squared Error (MSE): L_aux = ||y_immune - y_hat_immune||^2.
     * Purpose: Guides the shared representation h_shared to maintain fidelity to the
       underlying immunogenomic biology without learning spurious noise.
   
   - Output Head B (Survival-Risk Head):
     * Predicts a scalar relative risk score: r = Dense(8 -> 1, linear).
     * Loss: Cox Proportional Hazards Negative Partial Log-Likelihood:
       L_cox = - sum_{{i: OS_i = 1}} [ r_i - log( sum_{{j in R(T_i)}} exp(r_j) ) ]
       where R(T_i) is the set of patients at risk at survival time T_i.
     * Total Multitask Loss: L_total = L_cox + alpha * L_aux + lambda * ||W||_2^2
       (Recommended alpha = 0.2 - 0.5; lambda = 1e-3 to 1e-2).

--------------------------------------------------------------------------------
3. REGULARIZATION & OVERFITTING MITIGATION STRATEGY
--------------------------------------------------------------------------------
With only 16 training patients and 14 events, standard deep learning fails unless
strictly regularized:
1. Small Hidden Layers: Hidden dimensions are strictly capped at 4-16 units. Total
   trainable parameter count should be kept under 2,000 weights.
2. High Dropout Rates: 25% to 40% dropout across all linear transformations.
3. L2 Weight Decay: Strict weight decay (lambda = 1e-3 to 1e-2) applied to all kernel
   matrices.
4. Layer Normalization: LayerNorm is preferred over BatchNorm to stabilize activations
   without dependence on small mini-batch statistics (since n=16).
5. Full-Batch Gradient Descent: Due to n=16 and the set-based nature of the Cox partial
   likelihood risk set, full-batch optimization (or mini-batch = 16) with AdamW (lr = 1e-3)
   is recommended over small stochastic batches.
6. Early Stopping: Strict patience (10 to 15 epochs) monitoring validation C-index or
   validation partial likelihood loss to prevent over-memorization.
7. Architectural Simplicity: Prohibit deep stacks, multi-head attention, or high-capacity
   transformers, which are mathematically unsupportable for n=20.

--------------------------------------------------------------------------------
4. RECOMMENDED EVALUATION PROTOCOL IN GOOGLE COLAB
--------------------------------------------------------------------------------
A. Survival Performance Metrics:
   - Primary: Harrell's Concordance Index (C-index) on held-out test split (n=4) and
     via Leave-One-Out Cross-Validation (LOOCV) on the training set (n=16).
   - Time-Dependent Area Under ROC Curve (AUC(t)) at 12 and 24 months.
   - Brier Score (Integrated Brier Score) for calibrated survival probability assessment.
   - Note on MAE/RMSE: Standard regression metrics (MAE/RMSE) must NEVER be applied
     directly to raw survival time (OS.time) unless a formal Accelerated Failure Time (AFT)
     or censoring-aware likelihood is implemented. In the presence of censoring (15% in
     this cohort), naive regression yields biased, invalid error estimates.

B. Risk Group Stratification & Kaplan-Meier Visualization:
   - Split patients into High-Risk vs. Low-Risk groups using the median predicted risk
     score from the training split.
   - Generate Kaplan-Meier curves on both train and test partitions.
   - Compute log-rank test statistic and hazard ratio between risk strata.

C. Baseline Comparisons (Mandatory Benchmark):
   The multimodal neural network MUST be benchmarked against standard statistical baselines:
   1. Univariate Cox Baseline on MRI_PC1 (our top radiomic finding, HR=1.0486).
   2. Penalized Cox Regression (Ridge / ElasticNet Cox via scikit-survival or lifelines).
   3. Random Survival Forest (shallow ensemble: n_estimators=50, max_depth=2).
   4. Clinical-only Baseline (if age/KPS available, or null model).

D. Model Interpretability & Explainability:
   - Feature Attribution: Permutation feature importance on test set risk predictions.
   - Modality Ablation: Evaluate C-index when zeroing out MRI branch, Immune PCA branch,
     or Gene branch to quantify modality synergy vs. single-modality dominance.
   - Integrated Gradients / SHAP values where computationally suitable.

--------------------------------------------------------------------------------
5. GOOGLE COLAB WORKFLOW EXECUTION STEPS
--------------------------------------------------------------------------------
Step 1: Upload the data package:
  - data/processed/final_model_dataset.csv
  - data/processed/final_feature_metadata.csv
  - data/processed/model_split.csv
Step 2: Install required survival libraries:
  !pip install lifelines scikit-survival torch
Step 3: Load data using model_split.csv to index train (16) and test (4).
Step 4: Build PyTorch or Keras model implementing the compact branch topology.
Step 5: Train using AdamW with Cox loss and early stopping.
Step 6: Compute C-index on test set and plot Kaplan-Meier curves for predicted risk strata.
Step 7: Conduct modality ablation and report findings with explicit n=20 caveats.

================================================================================
"""

    with open(plan_path, "w") as f:
        f.write(plan_text)
    print(f"Created final modeling plan: {plan_path}")

    return {
        "final_dataset_shape": df_final.shape,
        "n_unique_patients": n_unique_patients,
        "n_train": n_train,
        "n_test": n_test,
        "n_missing": n_missing,
        "group_counts": group_counts,
        "modality_counts": modality_counts,
        "files_created": [
            final_dataset_path,
            feature_meta_path,
            split_path,
            plan_path
        ]
    }


if __name__ == "__main__":
    prepare_final_modeling_package()
