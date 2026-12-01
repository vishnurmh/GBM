# Explainable Multimodal Deep Learning Framework for Immune Phenotype Prediction and Survival Stratification in Glioblastoma (GBM)

## Overview
This repository contains the implementation of a multimodal deep learning framework designed to integrate clinical, imaging (e.g., MRI), and molecular/genomic data for:
1. **Immune Phenotype Prediction**: Classifying or characterizing tumor immune microenvironment phenotypes in Glioblastoma.
2. **Survival Stratification**: Predicting patient overall survival and stratifying risk groups using multimodal representations.
3. **Model Explainability**: Providing interpretable feature attributions across imaging and molecular modalities.

---

## Project Structure

```text
GBM_Project/
│
├── data/
│   ├── raw/                  # Raw input datasets (imaging, genomics, clinical)
│   └── processed/            # Preprocessed multimodal datasets
│
├── src/
│   ├── __init__.py           # Package marker
│   ├── preprocessing.py      # Modality-specific preprocessing pipelines
│   ├── patient_matching.py   # Multi-omics and imaging patient cohort alignment
│   ├── immune_features.py    # Immune signature extraction and quantification
│   ├── model.py              # Multimodal fusion neural network architecture
│   ├── train.py              # Training loop, loss functions, optimization
│   ├── evaluation.py         # Evaluation metrics (C-index, AUC, survival curves)
│   └── explainability.py     # Attribution methods (e.g., SHAP, Integrated Gradients)
│
├── results/
│   ├── figures/              # Output plots, survival curves, attribution maps
│   └── tables/               # Quantitative performance metrics and logs
│
├── main.py                   # Main project entry point / CLI orchestrator
├── requirements.txt          # Python dependencies
└── README.md                 # Project documentation
```

---

## Roadmap

- [x] **Step 1**: Repository structure & modular codebase initialization
- [ ] **Step 2**: Data acquisition, directory configuration, and raw data ingestion
- [ ] **Step 3**: Data preprocessing & cross-modal patient alignment
- [ ] **Step 4**: Immune feature profiling & ground truth phenotype definition
- [ ] **Step 5**: Multimodal architecture design & fusion mechanism implementation
- [ ] **Step 6**: Model training, loss formulation, and survival risk optimization
- [ ] **Step 7**: Validation, benchmarking, and survival stratification evaluation
- [ ] **Step 8**: Model interpretability, feature importance, and biomarker extraction
