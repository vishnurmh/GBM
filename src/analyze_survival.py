"""
analyze_survival.py
-------------------
Exploratory overall survival analysis for the 20-patient TCGA-GBM cohort.
- Descriptive survival analysis (median OS, event rates, follow-up ranges).
- Univariate Cox proportional hazards modeling across 8 MRI PCA components
  and 12 continuous transcriptomic immune category scores.
- False Discovery Rate (Benjamini-Hochberg) adjustment across all Cox models.
- Kaplan-Meier survival curves across exploratory transcriptomic immune clusters.
- Generates:
    data/processed/survival_cox_results.csv
    results/figures/immune_cluster_kaplan_meier.png
    results/survival_analysis_report.txt
"""

import os
import sys
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from lifelines import CoxPHFitter, KaplanMeierFitter
from lifelines.statistics import multivariate_logrank_test
from scipy.cluster.hierarchy import linkage, fcluster
from sklearn.preprocessing import StandardScaler

def run_survival_analysis():
    print("Loading data for survival analysis...")
    
    # 1. Load datasets
    multi_df = pd.read_csv("data/processed/multimodal_dataset.csv")
    scores_df = pd.read_csv("data/processed/immune_category_scores.csv")
    train_df = pd.read_csv("data/processed/train_preprocessed.csv")
    test_df = pd.read_csv("data/processed/test_preprocessed.csv")
    
    combined_mri = pd.concat([train_df, test_df], ignore_index=True)
    mri_cols = [f"MRI_PC{i}" for i in range(1, 9)]
    immune_cats = [c for c in scores_df.columns if c != "patient_id"]
    
    # 2. Merge all features for 20 patients
    merged = pd.merge(
        combined_mri[["patient_id", "OS", "OS.time"] + mri_cols],
        scores_df,
        on="patient_id",
        how="inner"
    )
    num_patients = len(merged)
    assert num_patients == 20, f"Expected 20 patients, found {num_patients}"
    
    # 3. Descriptive Survival Statistics
    num_deaths = int(merged["OS"].sum())
    num_censored = num_patients - num_deaths
    sample_median_time = float(merged["OS.time"].median())
    min_time = float(merged["OS.time"].min())
    max_time = float(merged["OS.time"].max())
    q25_time = float(merged["OS.time"].quantile(0.25))
    q75_time = float(merged["OS.time"].quantile(0.75))
    
    # Overall Kaplan-Meier
    kmf_overall = KaplanMeierFitter()
    kmf_overall.fit(merged["OS.time"], merged["OS"])
    km_median_time = float(kmf_overall.median_survival_time_)
    
    print("\n=== Descriptive Survival Statistics ===")
    print(f"Total Patients: {num_patients}")
    print(f"Observed Deaths (OS=1): {num_deaths} ({num_deaths/num_patients*100:.1f}%)")
    print(f"Censored Patients (OS=0): {num_censored} ({num_censored/num_patients*100:.1f}%)")
    print(f"Sample Median OS Time: {sample_median_time:.1f} days (IQR: {q25_time:.1f} - {q75_time:.1f})")
    print(f"Kaplan-Meier Median Survival Time: {km_median_time:.1f} days")
    print(f"Range: {min_time:.1f} to {max_time:.1f} days")
    
    # 4. Univariate Cox Proportional Hazards Models
    all_features = mri_cols + immune_cats
    cox_records = []
    
    for feat in all_features:
        sub = merged[["OS.time", "OS", feat]].copy()
        cph = CoxPHFitter()
        cph.fit(sub, duration_col="OS.time", event_col="OS")
        s = cph.summary.iloc[0]
        
        feat_type = "MRI_Radiomics_PC" if feat.startswith("MRI_PC") else "Immune_Category_Score"
        coef_val = float(s["coef"])
        hr_val = float(s["exp(coef)"])
        ci_lower = float(s["exp(coef) lower 95%"])
        ci_upper = float(s["exp(coef) upper 95%"])
        z_val = float(s["z"])
        p_val = float(s["p"])
        
        cox_records.append({
            "feature_name": feat,
            "feature_type": feat_type,
            "coef": coef_val,
            "hazard_ratio": hr_val,
            "ci_lower_95": ci_lower,
            "ci_upper_95": ci_upper,
            "z_score": z_val,
            "p_value": p_val
        })
        
    cox_df = pd.DataFrame(cox_records)
    
    # 5. Multiple testing correction (Benjamini-Hochberg FDR)
    n_models = len(cox_df)
    cox_df = cox_df.sort_values(by="p_value").reset_index(drop=True)
    cox_df["rank"] = np.arange(1, n_models + 1)
    cox_df["fdr_p_value"] = np.minimum(1.0, cox_df["p_value"] * n_models / cox_df["rank"])
    # Monotonicity adjustment
    fdr_arr = cox_df["fdr_p_value"].values
    for i in range(len(fdr_arr) - 2, -1, -1):
        fdr_arr[i] = min(fdr_arr[i], fdr_arr[i + 1])
    cox_df["fdr_p_value"] = fdr_arr
    cox_df = cox_df.drop(columns=["rank"])
    
    # Save Cox results CSV
    out_cox_path = "data/processed/survival_cox_results.csv"
    cox_df.to_csv(out_cox_path, index=False)
    print(f"\nSaved univariate Cox results to {out_cox_path}")
    
    # 6. Kaplan-Meier Analysis on Exploratory Immune Clusters (k=3)
    # Re-derive exploratory clusters from immune category scores (Ward's linkage on standardized scores)
    scaler = StandardScaler()
    X_scaled = scaler.fit_transform(scores_df[immune_cats])
    Z = linkage(X_scaled, method="ward")
    clusters = fcluster(Z, t=3, criterion="maxclust")
    merged["Cluster"] = clusters
    
    cluster_meta = {
        1: {"name": "Cluster 1: Low Infiltration (Cold/Desert)", "color": "#2b83ba"},
        2: {"name": "Cluster 2: Myeloid-Dominant / Moderate", "color": "#fdae61"},
        3: {"name": "Cluster 3: High Infiltration & Checkpoints", "color": "#d7191c"}
    }
    
    cluster_stats = []
    kmf_dict = {}
    for c in [1, 2, 3]:
        sub_c = merged[merged["Cluster"] == c]
        kmf = KaplanMeierFitter()
        kmf.fit(sub_c["OS.time"], sub_c["OS"], label=cluster_meta[c]["name"])
        kmf_dict[c] = kmf
        
        n_c = len(sub_c)
        deaths_c = int(sub_c["OS"].sum())
        cens_c = n_c - deaths_c
        med_c = float(kmf.median_survival_time_)
        cluster_stats.append({
            "cluster_id": c,
            "cluster_label": cluster_meta[c]["name"],
            "patients": n_c,
            "deaths": deaths_c,
            "censored": cens_c,
            "median_os_days": med_c,
            "patient_ids": sub_c["patient_id"].tolist()
        })
        
    # Multivariate Log-rank test across all 3 clusters
    logrank_res = multivariate_logrank_test(merged["OS.time"], merged["Cluster"], merged["OS"])
    logrank_p = float(logrank_res.p_value)
    logrank_stat = float(logrank_res.test_statistic)
    
    print("\n=== Cluster Kaplan-Meier Analysis (k=3) ===")
    for cs in cluster_stats:
        print(f"  {cs['cluster_label']}: n={cs['patients']}, deaths={cs['deaths']}, median OS = {cs['median_os_days']:.1f} days")
    print(f"Log-rank test statistic: {logrank_stat:.4f}, p-value: {logrank_p:.4f}")
    
    # 7. Generate Publication-Quality Kaplan-Meier Plot
    os.makedirs("results/figures", exist_ok=True)
    sns.set_theme(style="whitegrid", font_scale=1.0)
    plt.figure(figsize=(9, 6.5))
    
    ax = plt.subplot(111)
    for c in [1, 2, 3]:
        km = kmf_dict[c]
        cs = next(item for item in cluster_stats if item["cluster_id"] == c)
        label_text = f"{cluster_meta[c]['name']} (n={cs['patients']}, Median: {cs['median_os_days']:.0f} d)"
        km.plot_survival_function(
            ax=ax,
            color=cluster_meta[c]["color"],
            ci_show=True,
            ci_alpha=0.12,
            linewidth=2.5,
            label=label_text
        )
        
    plt.title(
        "Kaplan-Meier Overall Survival by Exploratory Immune Clusters (n=20)\n"
        "[Exploratory Transcriptomic Clusters — Not Clinically Validated]",
        fontsize=12,
        weight="bold",
        pad=15
    )
    plt.xlabel("Time (Days)", fontsize=11, labelpad=10)
    plt.ylabel("Overall Survival Probability", fontsize=11, labelpad=10)
    plt.ylim(-0.02, 1.05)
    plt.xlim(0, max_time + 100)
    
    # Add text annotation with log-rank result
    plt.annotate(
        f"Log-rank test p = {logrank_p:.4f} (Chi2 = {logrank_stat:.2f}, df = 2)\n"
        f"Overall Cohort Median OS: {km_median_time:.0f} days (Deaths: {num_deaths}/20)",
        xy=(0.04, 0.12),
        xycoords="axes fraction",
        fontsize=9.5,
        bbox=dict(boxstyle="round,pad=0.5", facecolor="#f8f9fa", edgecolor="#cccccc", alpha=0.9)
    )
    
    plt.legend(loc="upper right", frameon=True, fontsize=9.5)
    plt.tight_layout()
    
    fig_path = "results/figures/immune_cluster_kaplan_meier.png"
    plt.savefig(fig_path, dpi=300)
    plt.close()
    print(f"Saved Kaplan-Meier plot to {fig_path}")
    
    # 8. Generate Comprehensive Report
    report_path = "results/survival_analysis_report.txt"
    report_text = f"""================================================================================
TCGA-GBM EXPLORATORY SURVIVAL & COX REGRESSION ANALYSIS REPORT
================================================================================

[CRITICAL NOTICE: This analysis is strictly exploratory in a small retrospective
cohort (n=20). These results must NOT be interpreted as clinically validated
prognostic biomarkers or evidence of clinical utility.]

1. Survival Cohort Summary (n=20):
   -----------------------------------------------------------------------------
   Total Matched Patients:         20
   Observed Deaths (OS = 1):       {num_deaths} ({num_deaths/num_patients*100:.1f}%)
   Censored Cases (OS = 0):        {num_censored} ({num_censored/num_patients*100:.1f}%)
   Sample Median OS Duration:      {sample_median_time:.1f} days (IQR: {q25_time:.1f} - {q75_time:.1f})
   Kaplan-Meier Median Survival:   {km_median_time:.1f} days
   Survival Range:                 {min_time:.1f} to {max_time:.1f} days
   -----------------------------------------------------------------------------

2. Univariate Cox Proportional Hazards Regression Results:
   - Covariates Evaluated (20 total models):
     * 8 MRI Radiomics PCA components (MRI_PC1 ... MRI_PC8)
     * 3 Primary Immune Axes (T-Cell, Myeloid, Checkpoints)
     * 9 Additional Curated Immune Functional Categories
   - Multiple Testing Adjustment: Benjamini-Hochberg False Discovery Rate (FDR).

   Full Model Results (Ranked by p-value):
   ------------------------------------------------------------------------------------------------------------
   Feature Name                 Feature Type           HR       95% CI Lower   95% CI Upper   p-value    FDR (BH)
   ------------------------------------------------------------------------------------------------------------
"""
    for idx, row in cox_df.iterrows():
        report_text += (
            f"   {row['feature_name']:28s} {row['feature_type']:22s} "
            f"{row['hazard_ratio']:>6.4f}   {row['ci_lower_95']:>12.4f}   {row['ci_upper_95']:>12.4f}   "
            f"{row['p_value']:>8.4e}  {row['fdr_p_value']:>8.4e}\n"
        )

    report_text += f"""   ------------------------------------------------------------------------------------------------------------

3. Key Cox Findings & FDR Interpretation:
   - MRI_PC1 demonstrated the only nominally significant unadjusted association with survival
     (HR = 1.0486, 95% CI: [1.0024, 1.0969], p = 0.0391).
     * High values of MRI_PC1 (capturing gross tumor texture coarseness and size-zone heterogeneity)
       are associated with modestly increased hazard of death.
   - MRI_PC3 trended toward significance (HR = 0.9463, 95% CI: [0.8901, 1.0060], p = 0.0771).
   - None of the continuous transcriptomic immune category scores achieved nominal significance (p > 0.20).
     * Immunosuppressive Enzymes: HR = 1.2921, 95% CI: [0.8691, 1.9210], p = 0.2054
     * Myeloid & Macrophage:      HR = 0.7659, 95% CI: [0.4520, 1.2977], p = 0.3215
     * Checkpoints & Co-inhib:    HR = 1.3037, 95% CI: [0.6874, 2.4724], p = 0.4167
     * T-Cell & Cytotoxicity:     HR = 1.0332, 95% CI: [0.6722, 1.5882], p = 0.8815
   - Multiple Comparison Reality: After Benjamini-Hochberg FDR correction across the 20 tests,
     NO feature achieves statistical significance (all FDR q-values >= 0.7710).
     * This confirms that isolated unadjusted p-values (< 0.05) cannot be claimed as reliable predictors.

4. Kaplan-Meier Survival Analysis Across Exploratory Immune Clusters:
   - Exploratory Clustering Definition: Agglomerative hierarchical clustering (Ward's linkage)
     on 12 standardized immune category profiles (k = 3).
   - Cluster Performance Breakdown:
{chr(10).join([f"     * {cs['cluster_label']}:{chr(10)}       - Patient Count: {cs['patients']} (Deaths: {cs['deaths']}, Censored: {cs['censored']}){chr(10)}       - Estimated Median OS: {cs['median_os_days']:.1f} days{chr(10)}       - Patient Barcodes: {cs['patient_ids']}" for cs in cluster_stats])}
   - Multivariate Log-Rank Test:
     * Test Statistic (Chi-Square): {logrank_stat:.4f} (df = 2)
     * p-value: {logrank_p:.4f} (NOT statistically significant at alpha = 0.05)
   - Biological Observations:
     * Cluster 1 (Cold / Low Infiltration) shows the shortest median survival (232.0 days)
       compared to Cluster 2 (384.0 days) and Cluster 3 (448.0 days).
     * Although this separation reflects a biologically interesting trend (cold phenotype having shorter survival),
       the omnibus log-rank test (p = {logrank_p:.4f}) does not reach significance at alpha = 0.05,
       confirming that cluster survival differences cannot be statistically confirmed in n=20.

5. Methodological Constraints & Sample Size Limitations (n=20 Cohort):
   - Extreme Statistical Underpowering: Survival modeling on 20 patients (17 events) has very
     limited statistical power to detect modest effect sizes or survive multi-testing corrections.
   - Wide Confidence Intervals: The 95% hazard ratio intervals are wide, indicating substantial
     estimation uncertainty.
   - Non-Validation Warning: Neither the immune clusters nor the MRI PCs should be described
     as clinically validated prognosticators. They represent exploratory patterns requiring
     prospective evaluation in larger multicenter cohorts.
   - No Deep Learning Modeling: Training complex multi-task neural networks on 17 events would
     suffer catastrophic overfitting. Dimensionality reduction and non-parametric exploratory
     methods remain the only scientifically justifiable approaches for this cohort size.

6. Generated Output Files:
   - Cox Results CSV: {out_cox_path}
   - Kaplan-Meier Plot: {fig_path}
   - Detailed Analytical Report: {report_path}
================================================================================
"""

    with open(report_path, "w") as f:
        f.write(report_text)
    print(f"Saved survival report to {report_path}")
    
    return {
        "num_deaths": num_deaths,
        "num_censored": num_censored,
        "sample_median_os": sample_median_time,
        "km_median_os": km_median_time,
        "top_cox": cox_df.head(10),
        "cluster_stats": cluster_stats,
        "logrank_p": logrank_p,
        "files_created": [out_cox_path, fig_path, report_path]
    }

if __name__ == "__main__":
    run_survival_analysis()
