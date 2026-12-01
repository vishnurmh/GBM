"""
immune_features.py
------------------
Immune feature quantification and immune microenvironment phenotype definition.
Handles:
- Derivation of immune infiltration scores from transcriptomic profiles (e.g., ssGSEA, xCell, ESTIMATE).
- Quantification of immune checkpoint marker expressions (e.g., CD274/PD-L1, CTLA4, PDCD1).
- Definition of target immune phenotypes (e.g., 'hot' inflamed vs. 'cold' desert vs. immunosuppressive).
"""

from typing import Any, Dict, List, Optional, Tuple
import os
import pandas as pd
import numpy as np


# Recognized candidate immune-related gene panel
# Curated from ImmPort (NIH/NIAID), TCGA Pan-Cancer Immune Landscape (Thorsson et al., Immunity 2018),
# and NanoString IO 360 / Ayers et al. (J Clin Invest 2017).
CANDIDATE_IMMUNE_GENES: List[Dict[str, str]] = [
    # 1. Immune Checkpoints & Co-inhibition / Co-stimulation
    {"symbol": "CD274", "category": "Checkpoints & Co-inhibition", "description": "PD-L1; primary checkpoint ligand", "source": "ImmPort / NanoString IO360"},
    {"symbol": "PDCD1", "category": "Checkpoints & Co-inhibition", "description": "PD-1; primary checkpoint receptor", "source": "ImmPort / NanoString IO360"},
    {"symbol": "PDCD1LG2", "category": "Checkpoints & Co-inhibition", "description": "PD-L2; checkpoint ligand", "source": "ImmPort / NanoString IO360"},
    {"symbol": "CTLA4", "category": "Checkpoints & Co-inhibition", "description": "Cytotoxic T-lymphocyte associated protein 4", "source": "ImmPort / NanoString IO360"},
    {"symbol": "LAG3", "category": "Checkpoints & Co-inhibition", "description": "Lymphocyte activating 3", "source": "ImmPort / NanoString IO360"},
    {"symbol": "HAVCR2", "category": "Checkpoints & Co-inhibition", "description": "TIM-3; T-cell immunoglobulin and mucin domain 3", "source": "ImmPort / NanoString IO360"},
    {"symbol": "TIGIT", "category": "Checkpoints & Co-inhibition", "description": "T-cell immunoreceptor with Ig and ITIM domains", "source": "ImmPort / NanoString IO360"},
    {"symbol": "CD276", "category": "Checkpoints & Co-inhibition", "description": "B7-H3 checkpoint molecule", "source": "ImmPort / NanoString IO360"},
    {"symbol": "VTCN1", "category": "Checkpoints & Co-inhibition", "description": "B7-H4 immune checkpoint molecule", "source": "ImmPort / NanoString IO360"},
    {"symbol": "BTLA", "category": "Checkpoints & Co-inhibition", "description": "B and T lymphocyte associated", "source": "ImmPort / NanoString IO360"},
    {"symbol": "CD28", "category": "Co-stimulatory Pathways", "description": "T-cell co-stimulatory receptor", "source": "ImmPort / NanoString IO360"},
    {"symbol": "ICOS", "category": "Co-stimulatory Pathways", "description": "Inducible T-cell costimulator", "source": "ImmPort / NanoString IO360"},
    {"symbol": "ICOSLG", "category": "Co-stimulatory Pathways", "description": "ICOS ligand", "source": "ImmPort / NanoString IO360"},
    {"symbol": "CD40", "category": "Co-stimulatory Pathways", "description": "TNF-receptor superfamily member 5", "source": "ImmPort / NanoString IO360"},
    {"symbol": "CD40LG", "category": "Co-stimulatory Pathways", "description": "CD40 ligand", "source": "ImmPort / NanoString IO360"},
    {"symbol": "TNFRSF4", "category": "Co-stimulatory Pathways", "description": "OX40 receptor", "source": "ImmPort / NanoString IO360"},
    {"symbol": "TNFSF4", "category": "Co-stimulatory Pathways", "description": "OX40 ligand", "source": "ImmPort / NanoString IO360"},
    {"symbol": "TNFRSF9", "category": "Co-stimulatory Pathways", "description": "4-1BB receptor", "source": "ImmPort / NanoString IO360"},
    {"symbol": "TNFSF9", "category": "Co-stimulatory Pathways", "description": "4-1BB ligand", "source": "ImmPort / NanoString IO360"},
    {"symbol": "TNFRSF18", "category": "Co-stimulatory Pathways", "description": "GITR receptor", "source": "ImmPort / NanoString IO360"},
    {"symbol": "TNFSF18", "category": "Co-stimulatory Pathways", "description": "GITR ligand", "source": "ImmPort / NanoString IO360"},
    {"symbol": "IDO1", "category": "Immunosuppressive Enzymes", "description": "Indoleamine 2,3-dioxygenase 1", "source": "ImmPort / NanoString IO360"},
    {"symbol": "IDO2", "category": "Immunosuppressive Enzymes", "description": "Indoleamine 2,3-dioxygenase 2", "source": "ImmPort / NanoString IO360"},
    {"symbol": "VSIR", "category": "Checkpoints & Co-inhibition", "description": "V-set immunoregulatory receptor (VISTA)", "source": "ImmPort / NanoString IO360"},

    # 2. T-Cell Subsets & Cytotoxic Effectors
    {"symbol": "CD3D", "category": "T-Cell & Cytotoxicity", "description": "T-cell receptor CD3 delta chain", "source": "ImmPort / TCGA Immune Landscape"},
    {"symbol": "CD3E", "category": "T-Cell & Cytotoxicity", "description": "T-cell receptor CD3 epsilon chain", "source": "ImmPort / TCGA Immune Landscape"},
    {"symbol": "CD3G", "category": "T-Cell & Cytotoxicity", "description": "T-cell receptor CD3 gamma chain", "source": "ImmPort / TCGA Immune Landscape"},
    {"symbol": "CD4", "category": "T-Cell & Cytotoxicity", "description": "CD4 T-helper co-receptor", "source": "ImmPort / TCGA Immune Landscape"},
    {"symbol": "CD8A", "category": "T-Cell & Cytotoxicity", "description": "CD8 cytotoxic co-receptor alpha chain", "source": "ImmPort / TCGA Immune Landscape"},
    {"symbol": "CD8B", "category": "T-Cell & Cytotoxicity", "description": "CD8 cytotoxic co-receptor beta chain", "source": "ImmPort / TCGA Immune Landscape"},
    {"symbol": "GZMA", "category": "T-Cell & Cytotoxicity", "description": "Granzyme A (cytotoxic effector)", "source": "ImmPort / TCGA Immune Landscape"},
    {"symbol": "GZMB", "category": "T-Cell & Cytotoxicity", "description": "Granzyme B (cytotoxic effector)", "source": "ImmPort / TCGA Immune Landscape"},
    {"symbol": "GZMK", "category": "T-Cell & Cytotoxicity", "description": "Granzyme K (cytotoxic effector)", "source": "ImmPort / TCGA Immune Landscape"},
    {"symbol": "GZMH", "category": "T-Cell & Cytotoxicity", "description": "Granzyme H (cytotoxic effector)", "source": "ImmPort / TCGA Immune Landscape"},
    {"symbol": "PRF1", "category": "T-Cell & Cytotoxicity", "description": "Perforin 1", "source": "ImmPort / TCGA Immune Landscape"},
    {"symbol": "GNLY", "category": "T-Cell & Cytotoxicity", "description": "Granulysin", "source": "ImmPort / TCGA Immune Landscape"},
    {"symbol": "IFNG", "category": "T-Cell & Cytotoxicity", "description": "Interferon gamma", "source": "ImmPort / TCGA Immune Landscape"},
    {"symbol": "FAS", "category": "T-Cell & Cytotoxicity", "description": "Fas cell surface death receptor", "source": "ImmPort / TCGA Immune Landscape"},
    {"symbol": "FASLG", "category": "T-Cell & Cytotoxicity", "description": "Fas ligand (CD95L)", "source": "ImmPort / TCGA Immune Landscape"},

    # 3. Regulatory T-Cells & Immunosuppression
    {"symbol": "FOXP3", "category": "Treg & Immunosuppression", "description": "Forkhead box P3 (Treg master regulator)", "source": "ImmPort / TCGA Immune Landscape"},
    {"symbol": "IL2RA", "category": "Treg & Immunosuppression", "description": "Interleukin 2 receptor subunit alpha (CD25)", "source": "ImmPort / TCGA Immune Landscape"},
    {"symbol": "IKZF2", "category": "Treg & Immunosuppression", "description": "IKAROS family zinc finger 2 (Helios)", "source": "ImmPort / TCGA Immune Landscape"},
    {"symbol": "TGFB1", "category": "Treg & Immunosuppression", "description": "Transforming growth factor beta 1", "source": "ImmPort / TCGA Immune Landscape"},
    {"symbol": "TGFB2", "category": "Treg & Immunosuppression", "description": "Transforming growth factor beta 2", "source": "ImmPort / TCGA Immune Landscape"},
    {"symbol": "TGFB3", "category": "Treg & Immunosuppression", "description": "Transforming growth factor beta 3", "source": "ImmPort / TCGA Immune Landscape"},
    {"symbol": "IL10", "category": "Treg & Immunosuppression", "description": "Interleukin 10 (anti-inflammatory cytokine)", "source": "ImmPort / TCGA Immune Landscape"},
    {"symbol": "VEGFA", "category": "Treg & Immunosuppression", "description": "Vascular endothelial growth factor A", "source": "ImmPort / TCGA Immune Landscape"},
    {"symbol": "ARG1", "category": "Treg & Immunosuppression", "description": "Arginase 1 (metabolic immunosuppression)", "source": "ImmPort / TCGA Immune Landscape"},
    {"symbol": "ENTPD1", "category": "Treg & Immunosuppression", "description": "Ectonucleoside triphosphate diphosphohydrolase 1 (CD39)", "source": "ImmPort / TCGA Immune Landscape"},
    {"symbol": "NT5E", "category": "Treg & Immunosuppression", "description": "5-prime-nucleotidase ecto (CD73)", "source": "ImmPort / TCGA Immune Landscape"},

    # 4. Myeloid, Microglia & Macrophage Markers
    {"symbol": "CD68", "category": "Myeloid & Macrophage", "description": "Pan-macrophage marker", "source": "ImmPort / TCGA Immune Landscape"},
    {"symbol": "CD163", "category": "Myeloid & Macrophage", "description": "M2-like scavenger receptor marker", "source": "ImmPort / TCGA Immune Landscape"},
    {"symbol": "MRC1", "category": "Myeloid & Macrophage", "description": "Mannose receptor C type 1 (CD206)", "source": "ImmPort / TCGA Immune Landscape"},
    {"symbol": "CSF1", "category": "Myeloid & Macrophage", "description": "Colony stimulating factor 1 (M-CSF)", "source": "ImmPort / TCGA Immune Landscape"},
    {"symbol": "CSF1R", "category": "Myeloid & Macrophage", "description": "Colony stimulating factor 1 receptor", "source": "ImmPort / TCGA Immune Landscape"},
    {"symbol": "ITGAM", "category": "Myeloid & Macrophage", "description": "Integrin subunit alpha M (CD11b)", "source": "ImmPort / TCGA Immune Landscape"},
    {"symbol": "AIF1", "category": "Myeloid & Macrophage", "description": "Allograft inflammatory factor 1 (IBA1)", "source": "ImmPort / TCGA Immune Landscape"},
    {"symbol": "TMEM119", "category": "Myeloid & Macrophage", "description": "Transmembrane protein 119 (resident microglia)", "source": "ImmPort / TCGA Immune Landscape"},
    {"symbol": "P2RY12", "category": "Myeloid & Macrophage", "description": "Purinergic receptor P2Y12 (resident microglia)", "source": "ImmPort / TCGA Immune Landscape"},
    {"symbol": "SIGLEC1", "category": "Myeloid & Macrophage", "description": "Sialic acid binding Ig-like lectin 1 (CD169)", "source": "ImmPort / TCGA Immune Landscape"},
    {"symbol": "CD14", "category": "Myeloid & Macrophage", "description": "Monocyte LPS co-receptor", "source": "ImmPort / TCGA Immune Landscape"},
    {"symbol": "MARCO", "category": "Myeloid & Macrophage", "description": "Macrophage receptor with collagenous structure", "source": "ImmPort / TCGA Immune Landscape"},
    {"symbol": "NOS2", "category": "Myeloid & Macrophage", "description": "Nitric oxide synthase 2 (iNOS, M1 marker)", "source": "ImmPort / TCGA Immune Landscape"},

    # 5. Antigen Presentation (MHC Class I & II)
    {"symbol": "HLA-A", "category": "Antigen Presentation", "description": "Major histocompatibility complex class I, A", "source": "ImmPort / TCGA Immune Landscape"},
    {"symbol": "HLA-B", "category": "Antigen Presentation", "description": "Major histocompatibility complex class I, B", "source": "ImmPort / TCGA Immune Landscape"},
    {"symbol": "HLA-C", "category": "Antigen Presentation", "description": "Major histocompatibility complex class I, C", "source": "ImmPort / TCGA Immune Landscape"},
    {"symbol": "B2M", "category": "Antigen Presentation", "description": "Beta-2-microglobulin (MHC-I invariant chain)", "source": "ImmPort / TCGA Immune Landscape"},
    {"symbol": "TAP1", "category": "Antigen Presentation", "description": "Transporter 1, ATP binding cassette subfamily B member", "source": "ImmPort / TCGA Immune Landscape"},
    {"symbol": "TAP2", "category": "Antigen Presentation", "description": "Transporter 2, ATP binding cassette subfamily B member", "source": "ImmPort / TCGA Immune Landscape"},
    {"symbol": "TAPBP", "category": "Antigen Presentation", "description": "TAP binding protein (tapasin)", "source": "ImmPort / TCGA Immune Landscape"},
    {"symbol": "HLA-DRA", "category": "Antigen Presentation", "description": "Major histocompatibility complex class II, DR alpha", "source": "ImmPort / TCGA Immune Landscape"},
    {"symbol": "HLA-DRB1", "category": "Antigen Presentation", "description": "Major histocompatibility complex class II, DR beta 1", "source": "ImmPort / TCGA Immune Landscape"},
    {"symbol": "HLA-DPA1", "category": "Antigen Presentation", "description": "Major histocompatibility complex class II, DP alpha 1", "source": "ImmPort / TCGA Immune Landscape"},
    {"symbol": "HLA-DPB1", "category": "Antigen Presentation", "description": "Major histocompatibility complex class II, DP beta 1", "source": "ImmPort / TCGA Immune Landscape"},
    {"symbol": "HLA-DQA1", "category": "Antigen Presentation", "description": "Major histocompatibility complex class II, DQ alpha 1", "source": "ImmPort / TCGA Immune Landscape"},
    {"symbol": "HLA-DQB1", "category": "Antigen Presentation", "description": "Major histocompatibility complex class II, DQ beta 1", "source": "ImmPort / TCGA Immune Landscape"},
    {"symbol": "CIITA", "category": "Antigen Presentation", "description": "Class II major histocompatibility complex transactivator", "source": "ImmPort / TCGA Immune Landscape"},

    # 6. B-Cells & Plasma Cells
    {"symbol": "CD19", "category": "B-Cell & Plasma Cell", "description": "B-lymphocyte surface antigen B4", "source": "ImmPort / TCGA Immune Landscape"},
    {"symbol": "MS4A1", "category": "B-Cell & Plasma Cell", "description": "Membrane spanning 4-domains A1 (CD20)", "source": "ImmPort / TCGA Immune Landscape"},
    {"symbol": "CD79A", "category": "B-Cell & Plasma Cell", "description": "B-cell antigen receptor complex-associated protein alpha", "source": "ImmPort / TCGA Immune Landscape"},
    {"symbol": "CD79B", "category": "B-Cell & Plasma Cell", "description": "B-cell antigen receptor complex-associated protein beta", "source": "ImmPort / TCGA Immune Landscape"},
    {"symbol": "SDC1", "category": "B-Cell & Plasma Cell", "description": "Syndecan 1 (CD138, plasma cell marker)", "source": "ImmPort / TCGA Immune Landscape"},
    {"symbol": "MZB1", "category": "B-Cell & Plasma Cell", "description": "Marginal zone B and B1 cell specific protein", "source": "ImmPort / TCGA Immune Landscape"},

    # 7. NK Cells
    {"symbol": "NCAM1", "category": "NK Cell", "description": "Neural cell adhesion molecule 1 (CD56)", "source": "ImmPort / TCGA Immune Landscape"},
    {"symbol": "NCR1", "category": "NK Cell", "description": "Natural cytotoxicity triggering receptor 1 (NKp46)", "source": "ImmPort / TCGA Immune Landscape"},
    {"symbol": "NCR3", "category": "NK Cell", "description": "Natural cytotoxicity triggering receptor 3 (NKp30)", "source": "ImmPort / TCGA Immune Landscape"},
    {"symbol": "KLRD1", "category": "NK Cell", "description": "Killer cell lectin like receptor D1 (CD94)", "source": "ImmPort / TCGA Immune Landscape"},
    {"symbol": "KLRK1", "category": "NK Cell", "description": "Killer cell lectin like receptor K1 (NKG2D)", "source": "ImmPort / TCGA Immune Landscape"},
    {"symbol": "KLRC1", "category": "NK Cell", "description": "Killer cell lectin like receptor C1 (NKG2A)", "source": "ImmPort / TCGA Immune Landscape"},

    # 8. Dendritic Cells
    {"symbol": "CD1C", "category": "Dendritic Cell", "description": "CD1c molecule (cDC2 marker)", "source": "ImmPort / TCGA Immune Landscape"},
    {"symbol": "CLEC9A", "category": "Dendritic Cell", "description": "C-type lectin domain family 9 member A (cDC1 marker)", "source": "ImmPort / TCGA Immune Landscape"},
    {"symbol": "ITGAX", "category": "Dendritic Cell", "description": "Integrin subunit alpha X (CD11c)", "source": "ImmPort / TCGA Immune Landscape"},
    {"symbol": "BATF3", "category": "Dendritic Cell", "description": "Basic leucine zipper ATF-like transcription factor 3", "source": "ImmPort / TCGA Immune Landscape"},
    {"symbol": "XCR1", "category": "Dendritic Cell", "description": "X-C motif chemokine receptor 1 (cDC1 specific)", "source": "ImmPort / TCGA Immune Landscape"},
    {"symbol": "LAMP3", "category": "Dendritic Cell", "description": "Lysosomal associated membrane protein 3 (mature DC)", "source": "ImmPort / TCGA Immune Landscape"},

    # 9. Chemokines & Chemokine Receptors
    {"symbol": "CXCL9", "category": "Chemokines & Trafficking", "description": "C-X-C motif chemokine ligand 9 (MIG)", "source": "ImmPort / Chemokines"},
    {"symbol": "CXCL10", "category": "Chemokines & Trafficking", "description": "C-X-C motif chemokine ligand 10 (IP-10)", "source": "ImmPort / Chemokines"},
    {"symbol": "CXCL11", "category": "Chemokines & Trafficking", "description": "C-X-C motif chemokine ligand 11 (I-TAC)", "source": "ImmPort / Chemokines"},
    {"symbol": "CXCL12", "category": "Chemokines & Trafficking", "description": "C-X-C motif chemokine ligand 12 (SDF-1)", "source": "ImmPort / Chemokines"},
    {"symbol": "CXCR3", "category": "Chemokines & Trafficking", "description": "C-X-C motif chemokine receptor 3", "source": "ImmPort / Chemokines"},
    {"symbol": "CXCR4", "category": "Chemokines & Trafficking", "description": "C-X-C motif chemokine receptor 4", "source": "ImmPort / Chemokines"},
    {"symbol": "CCL2", "category": "Chemokines & Trafficking", "description": "C-C motif chemokine ligand 2 (MCP-1)", "source": "ImmPort / Chemokines"},
    {"symbol": "CCL3", "category": "Chemokines & Trafficking", "description": "C-C motif chemokine ligand 3 (MIP-1a)", "source": "ImmPort / Chemokines"},
    {"symbol": "CCL4", "category": "Chemokines & Trafficking", "description": "C-C motif chemokine ligand 4 (MIP-1b)", "source": "ImmPort / Chemokines"},
    {"symbol": "CCL5", "category": "Chemokines & Trafficking", "description": "C-C motif chemokine ligand 5 (RANTES)", "source": "ImmPort / Chemokines"},
    {"symbol": "CCR2", "category": "Chemokines & Trafficking", "description": "C-C motif chemokine receptor 2", "source": "ImmPort / Chemokines"},
    {"symbol": "CCR5", "category": "Chemokines & Trafficking", "description": "C-C motif chemokine receptor 5", "source": "ImmPort / Chemokines"},
    {"symbol": "CCR7", "category": "Chemokines & Trafficking", "description": "C-C motif chemokine receptor 7", "source": "ImmPort / Chemokines"},
    {"symbol": "CX3CL1", "category": "Chemokines & Trafficking", "description": "C-X3-C motif chemokine ligand 1 (Fractalkine)", "source": "ImmPort / Chemokines"},
    {"symbol": "CX3CR1", "category": "Chemokines & Trafficking", "description": "C-X3-C motif chemokine receptor 1", "source": "ImmPort / Chemokines"},

    # 10. Cytokines & Interferon Pathway Signaling
    {"symbol": "TNF", "category": "Cytokines & Interferon", "description": "Tumor necrosis factor alpha", "source": "ImmPort / Cytokines"},
    {"symbol": "IL1A", "category": "Cytokines & Interferon", "description": "Interleukin 1 alpha", "source": "ImmPort / Cytokines"},
    {"symbol": "IL1B", "category": "Cytokines & Interferon", "description": "Interleukin 1 beta", "source": "ImmPort / Cytokines"},
    {"symbol": "IL2", "category": "Cytokines & Interferon", "description": "Interleukin 2", "source": "ImmPort / Cytokines"},
    {"symbol": "IL6", "category": "Cytokines & Interferon", "description": "Interleukin 6", "source": "ImmPort / Cytokines"},
    {"symbol": "IL12A", "category": "Cytokines & Interferon", "description": "Interleukin 12 subunit alpha", "source": "ImmPort / Cytokines"},
    {"symbol": "IL12B", "category": "Cytokines & Interferon", "description": "Interleukin 12 subunit beta", "source": "ImmPort / Cytokines"},
    {"symbol": "IL15", "category": "Cytokines & Interferon", "description": "Interleukin 15", "source": "ImmPort / Cytokines"},
    {"symbol": "IL18", "category": "Cytokines & Interferon", "description": "Interleukin 18", "source": "ImmPort / Cytokines"},
    {"symbol": "STAT1", "category": "Cytokines & Interferon", "description": "Signal transducer and activator of transcription 1", "source": "ImmPort / Cytokines"},
    {"symbol": "STAT3", "category": "Cytokines & Interferon", "description": "Signal transducer and activator of transcription 3", "source": "ImmPort / Cytokines"},
    {"symbol": "IRF1", "category": "Cytokines & Interferon", "description": "Interferon regulatory factor 1", "source": "ImmPort / Cytokines"},
    {"symbol": "IRF7", "category": "Cytokines & Interferon", "description": "Interferon regulatory factor 7", "source": "ImmPort / Cytokines"},
    {"symbol": "ISG15", "category": "Cytokines & Interferon", "description": "ISG15 ubiquitin like modifier", "source": "ImmPort / Cytokines"},
    {"symbol": "MX1", "category": "Cytokines & Interferon", "description": "MX dynamin like GTPase 1", "source": "ImmPort / Cytokines"},
    {"symbol": "OAS1", "category": "Cytokines & Interferon", "description": "2-prime-5-prime-oligoadenylate synthetase 1", "source": "ImmPort / Cytokines"}
]


def get_candidate_immune_panel() -> pd.DataFrame:
    """Return the structured candidate immune gene panel as a pandas DataFrame."""
    return pd.DataFrame(CANDIDATE_IMMUNE_GENES)


def extract_matched_immune_expression(
    rnaseq_path: str = "data/raw/GeneExpression/TCGA.GBM.sampleMap_HiSeqV2/HiSeqV2",
    matched_patient_ids_path: str = "data/processed/matched_patient_ids.csv",
    output_expression_path: str = "data/processed/immune_gene_expression.csv",
    output_selected_genes_path: str = "data/processed/selected_immune_genes.csv"
) -> Tuple[pd.DataFrame, pd.DataFrame, Dict[str, Any]]:
    """
    Extract immune gene expression profiles for the matched patient cohort.

    Reads the raw RNA-seq matrix, filters to the matched patient cohort (prioritizing
    primary solid tumor samples '-01'), filters genes to candidate immune genes present
    in the dataset, and writes the processed artifacts.

    Parameters
    ----------
    rnaseq_path : str
        Path to raw RNA-seq tabular file (genes x samples).
    matched_patient_ids_path : str
        Path to CSV listing matched patient IDs.
    output_expression_path : str
        Output path for the processed immune gene expression matrix (patients x genes).
    output_selected_genes_path : str
        Output path for the catalog of selected immune genes.

    Returns
    -------
    Tuple[pd.DataFrame, pd.DataFrame, Dict[str, Any]]
        (expression_df, selected_genes_df, stats_dict)
    """
    # 1. Load matched patient IDs
    matched_df = pd.read_csv(matched_patient_ids_path)
    matched_patient_ids = matched_df["patient_id"].astype(str).str.strip().tolist()
    num_matched_patients = len(matched_patient_ids)

    # 2. Inspect RNA-seq header to map sample columns to patient IDs
    with open(rnaseq_path, "r") as f:
        header = f.readline().rstrip("\r\n").split("\t")

    gene_col_name = header[0]
    sample_columns = header[1:]

    patient_to_col: Dict[str, str] = {}
    col_to_patient: Dict[str, str] = {}
    for pid in matched_patient_ids:
        # Prioritize primary solid tumor sample type (-01)
        primary_col = f"{pid}-01"
        if primary_col in sample_columns:
            patient_to_col[pid] = primary_col
            col_to_patient[primary_col] = pid
        else:
            # Fallback to any matching vial for this patient
            candidates = [c for c in sample_columns if c.startswith(pid)]
            if candidates:
                patient_to_col[pid] = candidates[0]
                col_to_patient[candidates[0]] = pid

    if len(patient_to_col) != num_matched_patients:
        missing = set(matched_patient_ids) - set(patient_to_col.keys())
        raise ValueError(f"Could not map all matched patients to RNA-seq columns. Missing: {missing}")

    cols_to_read = [gene_col_name] + [patient_to_col[pid] for pid in matched_patient_ids]

    # 3. Read RNA-seq matrix for matched sample columns
    raw_sub_df = pd.read_csv(rnaseq_path, sep="\t", usecols=cols_to_read)

    # 4. Filter to candidate immune genes
    candidate_panel_df = get_candidate_immune_panel()
    num_candidates = len(candidate_panel_df)
    candidate_symbols = set(candidate_panel_df["symbol"])

    genes_in_rnaseq = set(raw_sub_df[gene_col_name].astype(str).str.strip())
    found_symbols = candidate_symbols.intersection(genes_in_rnaseq)
    num_found = len(found_symbols)

    # Filter candidate dataframe to only found genes
    selected_genes_df = candidate_panel_df[candidate_panel_df["symbol"].isin(found_symbols)].copy()
    selected_genes_df = selected_genes_df.sort_values(by=["category", "symbol"]).reset_index(drop=True)
    num_final_genes = len(selected_genes_df)

    # 5. Extract rows for selected genes and format matrix (patients x genes)
    matched_gene_df = raw_sub_df[raw_sub_df[gene_col_name].isin(found_symbols)].copy()
    matched_gene_df = matched_gene_df.set_index(gene_col_name)

    # Rename columns from sample barcode to normalized patient ID (TCGA-XX-XXXX)
    matched_gene_df = matched_gene_df.rename(columns=col_to_patient)

    # Transpose so rows are patients and columns are genes
    expr_matrix = matched_gene_df.T
    expr_matrix.index.name = "patient_id"

    # Ensure patient ordering matches the input matched_patient_ids list exactly
    expr_matrix = expr_matrix.reindex(matched_patient_ids)
    final_expression_df = expr_matrix.reset_index()

    # 6. Save processed outputs
    os.makedirs(os.path.dirname(output_expression_path), exist_ok=True)
    os.makedirs(os.path.dirname(output_selected_genes_path), exist_ok=True)

    final_expression_df.to_csv(output_expression_path, index=False)
    selected_genes_df.to_csv(output_selected_genes_path, index=False)

    stats = {
        "num_matched_patients": num_matched_patients,
        "num_candidate_immune_genes": num_candidates,
        "num_candidate_genes_found_in_rnaseq": num_found,
        "final_num_genes": num_final_genes,
        "missing_candidates": sorted(list(candidate_symbols - found_symbols))
    }

    return final_expression_df, selected_genes_df, stats


def compute_immune_scores(
    expression_df: pd.DataFrame,
    gene_signatures: Dict[str, List[str]],
    method: str = "mean"
) -> pd.DataFrame:
    """
    Calculate immune infiltration and pathway scores per patient.

    Parameters
    ----------
    expression_df : pd.DataFrame
        Normalized gene expression matrix (patients x genes) with patient_id column or index.
    gene_signatures : Dict[str, List[str]]
        Dictionary mapping immune cell types / signatures to gene symbols.
    method : str, default='mean'
        Scoring method ('mean' or 'zscore').

    Returns
    -------
    pd.DataFrame
        DataFrame of computed immune scores per patient.
    """
    df = expression_df.copy()
    if "patient_id" in df.columns:
        df = df.set_index("patient_id")

    scores_dict: Dict[str, pd.Series] = {}
    for sig_name, genes in gene_signatures.items():
        present_genes = [g for g in genes if g in df.columns]
        if not present_genes:
            continue
        if method == "mean":
            scores_dict[sig_name] = df[present_genes].mean(axis=1)
        elif method == "zscore":
            z_scores = (df[present_genes] - df[present_genes].mean()) / (df[present_genes].std() + 1e-8)
            scores_dict[sig_name] = z_scores.mean(axis=1)
        else:
            raise ValueError(f"Unsupported scoring method: {method}")

    scores_df = pd.DataFrame(scores_dict, index=df.index)
    return scores_df


def classify_immune_phenotypes(
    immune_scores_df: pd.DataFrame,
    score_column: str = "T-Cell & Cytotoxicity",
    thresholding_strategy: str = "median"
) -> pd.Series:
    """
    Assign categorical immune phenotype labels to patients based on score profiles.

    Parameters
    ----------
    immune_scores_df : pd.DataFrame
        Computed immune microenvironment metrics.
    score_column : str, default='T-Cell & Cytotoxicity'
        Column to base the binary/categorical thresholding on.
    thresholding_strategy : str, default='median'
        Rule for assigning phenotype classes ('median' or float cutoff).

    Returns
    -------
    pd.Series
        Patient-indexed series of immune phenotype categories ('immune_inflamed_high' vs 'immune_cold_low').
    """
    if score_column not in immune_scores_df.columns:
        score_column = immune_scores_df.columns[0]

    vals = immune_scores_df[score_column]
    if thresholding_strategy == "median":
        cutoff = vals.median()
    else:
        cutoff = float(thresholding_strategy)

    labels = np.where(vals >= cutoff, "immune_inflamed_high", "immune_cold_low")
    return pd.Series(labels, index=immune_scores_df.index, name="immune_phenotype")


if __name__ == "__main__":
    expr_df, genes_df, stats = extract_matched_immune_expression()
    print("=== Immune Feature Preparation Report ===")
    print(f"Number of matched patients: {stats['num_matched_patients']}")
    print(f"Number of candidate immune genes: {stats['num_candidate_immune_genes']}")
    print(f"Number of candidate genes found in RNA-seq: {stats['num_candidate_genes_found_in_rnaseq']}")
    print(f"Final number of genes: {stats['final_num_genes']}")
    print(f"Missing candidates: {stats['missing_candidates']}")

