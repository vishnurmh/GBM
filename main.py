"""
main.py
-------
Main execution entry point for the multimodal Glioblastoma research framework:
"An Explainable Multimodal Deep Learning Framework for Immune Phenotype Prediction 
and Survival Stratification in Glioblastoma"
"""

import argparse
import sys


def parse_args() -> argparse.Namespace:
    """Parse command-line arguments."""
    parser = argparse.ArgumentParser(
        description="Explainable Multimodal Deep Learning for GBM Immune Phenotyping and Survival Stratification"
    )
    parser.add_argument(
        "--mode",
        type=str,
        choices=["preprocess", "match", "train", "evaluate", "explain"],
        default="preprocess",
        help="Execution mode to run"
    )
    parser.add_argument(
        "--config",
        type=str,
        default="config.yaml",
        help="Path to configuration file"
    )
    return parser.parse_args()


def main() -> None:
    """Main workflow coordinator."""
    args = parse_args()
    print("=" * 80)
    print("Glioblastoma Multimodal Research Framework")
    print(f"Selected Mode: {args.mode}")
    print("=" * 80)

    if args.mode == "preprocess":
        print("[INFO] Data preprocessing pipeline selected.")
    elif args.mode == "match":
        print("[INFO] Cross-modal cohort matching selected.")
    elif args.mode == "train":
        print("[INFO] Model training selected.")
    elif args.mode == "evaluate":
        print("[INFO] Model evaluation selected.")
    elif args.mode == "explain":
        print("[INFO] Explainability and attribution analysis selected.")
    else:
        print(f"[WARN] Unknown mode: {args.mode}")


if __name__ == "__main__":
    main()
