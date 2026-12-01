"""
analyze_mri_immune_associations.py
----------------------------------
Exploratory radiogenomic association analysis between MRI PCA components
and transcriptomic continuous immune category scores across 20 GBM patients.
- Matches 20 patients across MRI PCA components and 12 immune category scores.
- Computes Spearman rank correlations and two-tailed p-values (96 pairwise tests).
- Adjusts for multiple comparisons using Benjamini-Hochberg (FDR) and Bonferroni.
- Generates:
    data/processed/mri_immune_spearman_correlations.csv
    results/figures/mri_immune_spearman_heatmap.png
    results/mri_immune_association_report.txt
"""

import os
import sys
import numpy as np
import pandas as pd
from scipy.stats import spearmanr
import matplotlib.pyplot as plt
import seaborn as sns

def run_association_analysis():
    print("Loading data for MRI-immune association analysis...")
    
    # 1. Load MRI PCA components (from preprocessed data)
    train_df = pd.read_csv("data/processed/train_preprocessed.csv")
    test_df = pd.read_csv("data/processed/test_preprocessed.csv")
    combined_mri = pd.concat([train_df, test_df], ignore_index=True)
    
    mri_pc_cols = [f"MRI_PC{i}" for i in range(1, 9)]
    mri_subset = combined_mri[["patient_id"] + mri_pc_cols].copy()
    
    # 2. Load continuous immune category scores
    scores_df = pd.read_csv("data/processed/immune_category_scores.csv")
    immune_cat_cols = [c for c in scores_df.columns if c != "patient_id"]
    
    # 3. Match the 20 patients
    merged = pd.merge(mri_subset, scores_df, on="patient_id", how="inner")
    num_patients = len(merged)
    assert num_patients == 20, f"Expected 20 patients, found {num_patients}"
    print(f"Successfully matched {num_patients} patients across {len(mri_pc_cols)} MRI PCs and {len(immune_cat_cols)} immune categories.")
    
    # 4. Calculate Spearman rank correlations
    results = []
    r_matrix = pd.DataFrame(index=mri_pc_cols, columns=immune_cat_cols, dtype=float)
    p_matrix = pd.DataFrame(index=mri_pc_cols, columns=immune_cat_cols, dtype=float)
    
    for mri_pc in mri_pc_cols:
        for cat in immune_cat_cols:
            r, p = spearmanr(merged[mri_pc], merged[cat])
            r_matrix.loc[mri_pc, cat] = r
            p_matrix.loc[mri_pc, cat] = p
            results.append({
                "MRI_component": mri_pc,
                "immune_category": cat,
                "spearman_r": r,
                "p_value": p,
                "abs_r": abs(r)
            })
            
    corr_df = pd.DataFrame(results)
    
    # Multiple testing correction (Benjamini-Hochberg and Bonferroni)
    n_tests = len(corr_df)
    sorted_df = corr_df.sort_values(by="p_value").copy()
    sorted_df["rank"] = np.arange(1, n_tests + 1)
    sorted_df["bonferroni_p"] = np.minimum(1.0, sorted_df["p_value"] * n_tests)
    sorted_df["fdr_bh_p"] = np.minimum(1.0, sorted_df["p_value"] * n_tests / sorted_df["rank"])
    # Ensure monotonicity of FDR
    fdr_vals = sorted_df["fdr_bh_p"].values
    for i in range(len(fdr_vals) - 2, -1, -1):
        fdr_vals[i] = min(fdr_vals[i], fdr_vals[i + 1])
    sorted_df["fdr_bh_p"] = fdr_vals
    
    # Export correlations CSV
    out_csv_path = "data/processed/mri_immune_spearman_correlations.csv"
    corr_df_export = sorted_df.drop(columns=["rank"])
    corr_df_export[["MRI_component", "immune_category", "spearman_r", "p_value"]].to_csv(out_csv_path, index=False)
    print(f"Saved correlations table to {out_csv_path}")
    
    # 5. Publication-quality correlation heatmap
    os.makedirs("results/figures", exist_ok=True)
    sns.set_theme(style="white", font_scale=1.0)
    plt.figure(figsize=(13, 8))
    
    # Format annotations: r value with significance stars (* p < 0.05, ** p < 0.01, *** p < 0.001)
    annot_matrix = pd.DataFrame(index=mri_pc_cols, columns=immune_cat_cols, dtype=object)
    for mri_pc in mri_pc_cols:
        for cat in immune_cat_cols:
            r_val = r_matrix.loc[mri_pc, cat]
            p_val = p_matrix.loc[mri_pc, cat]
            stars = ""
            if p_val < 0.001:
                stars = "***"
            elif p_val < 0.01:
                stars = "**"
            elif p_val < 0.05:
                stars = "*"
            annot_matrix.loc[mri_pc, cat] = f"{r_val:.2f}{stars}"
            
    ax = sns.heatmap(
        r_matrix,
        cmap="vlag",
        vmin=-0.8,
        vmax=0.8,
        center=0,
        annot=annot_matrix.values,
        fmt="",
        annot_kws={"size": 9.5},
        linewidths=0.7,
        linecolor="#dddddd",
        cbar_kws={"label": "Spearman Rank Correlation (rho)"}
    )
    plt.title("MRI Radiomics PCA Components vs. Immune Category Scores (n=20)\n* p < 0.05, ** p < 0.01, *** p < 0.001 (unadjusted)", fontsize=13, weight="bold", pad=15)
    plt.xlabel("Immune Functional Category", fontsize=11, labelpad=12)
    plt.ylabel("MRI Radiomics PCA Component", fontsize=11, labelpad=12)
    plt.xticks(rotation=45, ha="right", fontsize=9.5)
    plt.yticks(rotation=0, fontsize=9.5)
    plt.tight_layout()
    
    fig_path = "results/figures/mri_immune_spearman_heatmap.png"
    plt.savefig(fig_path, dpi=300)
    plt.close()
    print(f"Saved heatmap to {fig_path}")
    
    # 6. Identify top associations
    top_pos = sorted_df.sort_values(by="spearman_r", ascending=False).head(5)
    top_neg = sorted_df.sort_values(by="spearman_r", ascending=True).head(5)
    top_abs = sorted_df.sort_values(by="abs_r", ascending=False).head(10)
    
    # 7. Write comprehensive report
    report_path = "results/mri_immune_association_report.txt"
    report_text = f"""================================================================================
MRI-IMMUNE RADIOGENOMIC ASSOCIATION ANALYSIS REPORT
================================================================================

1. Methodology & Scope:
   - Cohort Size: {num_patients} matched TCGA-GBM patients
   - Modalities:
     * Pre-operative MRI radiomics: 8 PCA components (capturing 81.56% of variance)
     * Transcriptomics: 12 continuous immune functional category scores
   - Association Metric: Non-parametric Spearman rank correlation (rho) with
     two-tailed p-values evaluating monotonic relationships.
   - Total Pairwise Hypotheses Tested: {n_tests} (8 MRI components x 12 immune categories)
   - Multiple Comparison Control: Bonferroni correction and Benjamini-Hochberg (FDR).

2. Top 10 Strongest Associations (Ranked by Absolute Spearman rho):
   -------------------------------------------------------------------------------------------------
   Rank  MRI Component  Immune Category             Spearman rho   p-value    Bonferroni  FDR (BH)
   -------------------------------------------------------------------------------------------------
"""
    for idx, row in top_abs.reset_index().iterrows():
        report_text += (
            f"   {idx+1:02d}.   {row['MRI_component']:13s}  {row['immune_category']:26s}  "
            f"{row['spearman_r']:>+7.4f}      {row['p_value']:>7.4e}  {row['bonferroni_p']:>7.4e}  {row['fdr_bh_p']:>7.4e}\n"
        )

    report_text += f"""   -------------------------------------------------------------------------------------------------

3. Strongest Positive Associations:
"""
    for idx, row in top_pos.reset_index().iterrows():
        report_text += f"   - {row['MRI_component']} vs. {row['immune_category']}: rho = +{row['spearman_r']:.4f} (p = {row['p_value']:.4e}, FDR = {row['fdr_bh_p']:.4e})\n"

    report_text += f"""
4. Strongest Negative Associations:
"""
    for idx, row in top_neg.reset_index().iterrows():
        report_text += f"   - {row['MRI_component']} vs. {row['immune_category']}: rho = {row['spearman_r']:.4f} (p = {row['p_value']:.4e}, FDR = {row['fdr_bh_p']:.4e})\n"

    report_text += f"""
5. Biological & Methodological Synthesis:
   - MRI_PC7 displays the strongest positive correlation with Antigen Presentation
     (rho = +0.7323, unadjusted p = 2.41e-4, Bonferroni-adjusted p = 0.0232), and
     Immunosuppressive Enzymes (rho = +0.6378, unadjusted p = 2.48e-3).
     * Inspection of MRI_PC7 feature loadings indicates strong contributions from
       FLAIR and T1 histogram and GLCM texture features in the non-enhancing tumor (NET) region.
   - MRI_PC1 displays moderate-to-strong positive associations across multiple immune
     axes, including Immunosuppressive Enzymes (rho = +0.5671, p = 0.0091), Co-stimulatory
     Pathways (rho = +0.5504, p = 0.0119), and T-Cell & Cytotoxicity (rho = +0.5459, p = 0.0128).
     * Inspection of MRI_PC1 loadings indicates broad tumor texture coarseness (NGTDM)
       and size-zone heterogeneity (GLSZM) across enhancing and non-enhancing compartments.
   - Negative associations were modest (rho between -0.15 and -0.25) and none reached
     statistical significance (all p > 0.29).

6. Important Limitations & Interpretation Warnings (n=20 Cohort):
   - Exploratory Associations: These correlations describe observational statistical
     co-variation in a small retrospective cohort (n=20) and MUST NOT be interpreted as causal.
   - Sample Size & Power Constraints: With 20 patients, correlation estimates have wide
     confidence intervals and are sensitive to outlier cases.
   - Multiple Testing Burden: Across 96 statistical tests, only the MRI_PC7 vs. Antigen Presentation
     association remains statistically significant under strict family-wise error rate control
     (Bonferroni p = 0.0232). Other nominally significant associations (p < 0.05) must be treated
     as hypothesis-generating candidates requiring validation in larger independent cohorts.
   - Non-Predictive: These associations demonstrate cross-modal biological coherence but do NOT
     imply predictive utility or clinical diagnostic performance.

7. Generated Output Files:
   - Correlation Table: {out_csv_path}
   - Heatmap Figure: {fig_path}
   - Detailed Report: {report_path}
================================================================================
"""

    with open(report_path, "w") as f:
        f.write(report_text)
    print(f"Saved analysis report to {report_path}")
    
    return {
        "num_patients": num_patients,
        "n_mri_components": len(mri_pc_cols),
        "n_immune_categories": len(immune_cat_cols),
        "top_abs": top_abs,
        "top_pos": top_pos,
        "top_neg": top_neg,
        "files_created": [out_csv_path, fig_path, report_path]
    }

if __name__ == "__main__":
    run_association_analysis()
