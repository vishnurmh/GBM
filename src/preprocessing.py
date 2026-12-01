"""
preprocessing.py
----------------
Data preprocessing pipelines for multimodal Glioblastoma (GBM) datasets.
Handles:
- Neuroimaging (MRI) volume preprocessing, intensity normalization, skull stripping, and spatial resampling.
- Genomic / transcriptomic data preprocessing, filtering, normalization, and scaling.
- Clinical covariate encoding and missing value imputation.
"""

from typing import Any, Dict, List, Optional, Tuple, Union
import json
import os
import numpy as np
import pandas as pd
from sklearn.base import BaseEstimator, TransformerMixin
from sklearn.decomposition import PCA
from sklearn.feature_selection import VarianceThreshold
from sklearn.impute import SimpleImputer
from sklearn.preprocessing import StandardScaler


class MultimodalPreprocessor(BaseEstimator, TransformerMixin):
    """
    Leakage-free preprocessing and feature reduction pipeline for multimodal GBM data.

    Coordinates:
    - Modality separation (clinical targets, MRI radiomics, immune genes).
    - Missingness filtering on training partition.
    - Robust median imputation for remaining numerical features.
    - Zero/near-zero variance feature filtering.
    - Z-score standardization fitted strictly on training data.
    - PCA dimensionality reduction fitted strictly on training data.
    """

    def __init__(
        self,
        max_missing_pct: float = 0.20,
        variance_threshold: float = 0.0,
        mri_pca_variance: float = 0.80,
        immune_pca_variance: float = 0.80,
        id_col: str = "patient_id",
        surv_cols: Optional[List[str]] = None,
        immune_gene_cols: Optional[List[str]] = None,
    ):
        self.max_missing_pct = max_missing_pct
        self.variance_threshold = variance_threshold
        self.mri_pca_variance = mri_pca_variance
        self.immune_pca_variance = immune_pca_variance
        self.id_col = id_col
        self.surv_cols = surv_cols or ["OS", "OS.time"]
        self.immune_gene_cols = immune_gene_cols

        # Fitted attributes
        self.is_fitted_ = False
        self.mri_initial_cols_: List[str] = []
        self.mri_removed_missing_: List[str] = []
        self.mri_retained_missing_: List[str] = []
        self.mri_retained_var_: List[str] = []
        self.immune_initial_cols_: List[str] = []
        self.immune_retained_var_: List[str] = []

        self.mri_imputer_: Optional[SimpleImputer] = None
        self.mri_var_selector_: Optional[VarianceThreshold] = None
        self.mri_scaler_: Optional[StandardScaler] = None
        self.pca_mri_: Optional[PCA] = None

        self.immune_var_selector_: Optional[VarianceThreshold] = None
        self.immune_scaler_: Optional[StandardScaler] = None
        self.pca_immune_: Optional[PCA] = None

        self.metadata_: Dict[str, Any] = {}

    def _identify_columns(self, df: pd.DataFrame) -> Tuple[List[str], List[str]]:
        """Identify MRI and immune gene columns from DataFrame."""
        reserved = set([self.id_col] + self.surv_cols)

        if self.immune_gene_cols is not None:
            immune_cols = [c for c in self.immune_gene_cols if c in df.columns]
        else:
            # Check for candidate genes or standard processed gene expression file
            ge_file = "data/processed/selected_immune_genes.csv"
            if os.path.exists(ge_file):
                cand_df = pd.read_csv(ge_file)
                known_genes = set(cand_df["symbol"].tolist())
                immune_cols = [c for c in df.columns if c in known_genes and c not in reserved]
            else:
                immune_cols = []

        mri_cols = [c for c in df.columns if c not in reserved and c not in set(immune_cols)]
        return mri_cols, immune_cols

    def fit(self, X: pd.DataFrame, y: Any = None) -> "MultimodalPreprocessor":
        """
        Fit all preprocessors strictly on the training partition.

        Parameters
        ----------
        X : pd.DataFrame
            Training multimodal dataset.
        y : Any, optional
            Ignored.
        """
        df = X.copy()
        mri_cols, immune_cols = self._identify_columns(df)
        self.mri_initial_cols_ = mri_cols
        self.immune_initial_cols_ = immune_cols

        # 1. MRI Missingness analysis on training partition
        mri_missing_pct = df[mri_cols].isnull().mean()
        self.mri_removed_missing_ = mri_missing_pct[mri_missing_pct > self.max_missing_pct].index.tolist()
        self.mri_retained_missing_ = mri_missing_pct[mri_missing_pct <= self.max_missing_pct].index.tolist()

        mri_df_filtered = df[self.mri_retained_missing_]

        # 2. MRI Imputation (Median)
        self.mri_imputer_ = SimpleImputer(strategy="median")
        mri_imputed = self.mri_imputer_.fit_transform(mri_df_filtered)

        # 3. MRI Variance Filtering
        self.mri_var_selector_ = VarianceThreshold(threshold=self.variance_threshold)
        mri_var_filtered = self.mri_var_selector_.fit_transform(mri_imputed)
        retained_mask = self.mri_var_selector_.get_support()
        self.mri_retained_var_ = [col for col, keep in zip(self.mri_retained_missing_, retained_mask) if keep]

        # 4. MRI Standardization
        self.mri_scaler_ = StandardScaler()
        mri_scaled = self.mri_scaler_.fit_transform(mri_var_filtered)

        # 5. MRI PCA
        self.pca_mri_ = PCA(n_components=self.mri_pca_variance, svd_solver="full")
        self.pca_mri_.fit(mri_scaled)

        # 6. Immune Gene Variance Filtering
        immune_df = df[self.immune_initial_cols_]
        self.immune_var_selector_ = VarianceThreshold(threshold=self.variance_threshold)
        immune_var_filtered = self.immune_var_selector_.fit_transform(immune_df)
        immune_mask = self.immune_var_selector_.get_support()
        self.immune_retained_var_ = [col for col, keep in zip(self.immune_initial_cols_, immune_mask) if keep]

        # 7. Immune Gene Standardization
        self.immune_scaler_ = StandardScaler()
        immune_scaled = self.immune_scaler_.fit_transform(immune_var_filtered)

        # 8. Immune Gene PCA
        self.pca_immune_ = PCA(n_components=self.immune_pca_variance, svd_solver="full")
        self.pca_immune_.fit(immune_scaled)

        # Store metadata
        self.is_fitted_ = True
        self.metadata_ = {
            "n_train_samples": len(df),
            "mri_features_before_filtering": len(self.mri_initial_cols_),
            "mri_features_removed_missingness": len(self.mri_removed_missing_),
            "mri_features_retained_missingness": len(self.mri_retained_missing_),
            "mri_features_retained_variance": len(self.mri_retained_var_),
            "num_mri_pca_components": int(self.pca_mri_.n_components_),
            "mri_pca_explained_variance_ratio": [float(v) for v in self.pca_mri_.explained_variance_ratio_],
            "mri_pca_cumulative_variance": float(np.sum(self.pca_mri_.explained_variance_ratio_)),
            "immune_features_before_filtering": len(self.immune_initial_cols_),
            "immune_features_retained_variance": len(self.immune_retained_var_),
            "num_immune_pca_components": int(self.pca_immune_.n_components_),
            "immune_pca_explained_variance_ratio": [float(v) for v in self.pca_immune_.explained_variance_ratio_],
            "immune_pca_cumulative_variance": float(np.sum(self.pca_immune_.explained_variance_ratio_)),
            "missingness_threshold": self.max_missing_pct,
            "variance_threshold": self.variance_threshold,
        }

        return self

    def transform(self, X: pd.DataFrame) -> pd.DataFrame:
        """
        Transform a dataset (train or test) using the parameters learned from train.

        Parameters
        ----------
        X : pd.DataFrame
            Dataset to transform.

        Returns
        -------
        pd.DataFrame
            Preprocessed multimodal dataframe with patient_id, survival targets,
            MRI PCA components, immune PCA components, and scaled immune genes.
        """
        if not self.is_fitted_:
            raise RuntimeError("MultimodalPreprocessor must be fitted on training data before calling transform.")

        df = X.copy()
        result_parts: List[pd.DataFrame] = []

        # 1. Preserve patient_id and survival variables if present
        meta_cols = [col for col in [self.id_col] + self.surv_cols if col in df.columns]
        if meta_cols:
            result_parts.append(df[meta_cols].reset_index(drop=True))

        # 2. Transform MRI features
        mri_df = df[self.mri_retained_missing_]
        mri_imputed = self.mri_imputer_.transform(mri_df)
        mri_var_filtered = self.mri_var_selector_.transform(mri_imputed)
        mri_scaled = self.mri_scaler_.transform(mri_var_filtered)
        mri_pca_feats = self.pca_mri_.transform(mri_scaled)

        mri_pca_cols = [f"MRI_PC{i+1}" for i in range(self.pca_mri_.n_components_)]
        mri_pca_df = pd.DataFrame(mri_pca_feats, columns=mri_pca_cols)
        result_parts.append(mri_pca_df)

        # 3. Transform Immune Gene features
        immune_df = df[self.immune_initial_cols_]
        immune_var_filtered = self.immune_var_selector_.transform(immune_df)
        immune_scaled = self.immune_scaler_.transform(immune_var_filtered)
        immune_pca_feats = self.pca_immune_.transform(immune_scaled)

        immune_pca_cols = [f"IMMUNE_PC{i+1}" for i in range(self.pca_immune_.n_components_)]
        immune_pca_df = pd.DataFrame(immune_pca_feats, columns=immune_pca_cols)
        result_parts.append(immune_pca_df)

        # 4. Also retain individual scaled immune genes
        immune_scaled_cols = [f"GENE_{g}" for g in self.immune_retained_var_]
        immune_scaled_df = pd.DataFrame(immune_scaled, columns=immune_scaled_cols)
        result_parts.append(immune_scaled_df)

        # Combine all parts
        transformed_df = pd.concat(result_parts, axis=1)
        return transformed_df

    def get_pca_loadings(self) -> Tuple[pd.DataFrame, pd.DataFrame]:
        """
        Return the PCA component loadings for MRI and immune genes.
        """
        if not self.is_fitted_:
            raise RuntimeError("Preprocessor must be fitted before obtaining PCA loadings.")

        mri_pca_cols = [f"MRI_PC{i+1}" for i in range(self.pca_mri_.n_components_)]
        mri_loadings = pd.DataFrame(
            self.pca_mri_.components_,
            columns=self.mri_retained_var_,
            index=mri_pca_cols
        )

        immune_pca_cols = [f"IMMUNE_PC{i+1}" for i in range(self.pca_immune_.n_components_)]
        immune_loadings = pd.DataFrame(
            self.pca_immune_.components_,
            columns=self.immune_retained_var_,
            index=immune_pca_cols
        )

        return mri_loadings, immune_loadings


def preprocess_imaging(image_path: str, **kwargs: Any) -> Any:
    """Preprocess raw MRI volumes (stub for deep 3D pipelines)."""
    raise NotImplementedError("Volume-level 3D preprocessing will be integrated for raw NIfTI files.")


def preprocess_genomics(expression_matrix_path: str, **kwargs: Any) -> Any:
    """Preprocess gene expression / transcriptomic profiling data."""
    raise NotImplementedError("Genomics preprocessing pipeline handled via MultimodalPreprocessor.")


def preprocess_clinical(clinical_data_path: str, **kwargs: Any) -> Any:
    """Preprocess clinical and demographic features."""
    raise NotImplementedError("Clinical preprocessing handled via MultimodalPreprocessor.")

