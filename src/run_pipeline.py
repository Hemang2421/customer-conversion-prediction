#!/usr/bin/env python
"""Run end-to-end pipeline (starter template).

This file is intentionally lightweight so GitHub visitors can:
- understand the steps quickly
- run the project without digging through a long notebook

Next steps for you:
- move reusable code from the notebook into functions here
- keep the notebook as a learning / explanation artifact
"""

import argparse
import pandas as pd

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--data", required=True, help="Path to CSV file")
    args = parser.parse_args()

    df = pd.read_csv(args.data)
    print("Loaded:", df.shape)
    print(df.head())

    print("\nTODO: Add preprocessing, modeling, and evaluation steps.")
    print("Tip: Keep the notebook as reference, but put reusable code in src/.")

if __name__ == "__main__":
    main()
