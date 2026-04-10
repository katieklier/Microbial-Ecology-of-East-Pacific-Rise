import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import sys
import re

def main():
    if len(sys.argv) != 4:
        print("Usage: python script.py <input_file> <phylum> <output_prefix>")
        sys.exit(1)

    infile = sys.argv[1]
    phylum = sys.argv[2]
    outprefix = sys.argv[3]

    # Load data
    df = pd.read_csv(infile, sep="\t")

    # Check phylum exists
    if phylum not in df["Phylum"].values:
        print(f"Phylum {phylum} not found in file.")
        sys.exit(1)

    # Extract row for chosen phylum
    row = df[df["Phylum"] == phylum].iloc[0].drop("Phylum")

    # Convert to long format
    data = []
    for col, val in row.items():
        if "_" not in col:
            continue
        depth, filt = col.split("_")
        data.append([depth, filt, float(val)])

    plot_df = pd.DataFrame(data, columns=["DepthLabel", "Filter", "Abundance"])


    # Set seaborn style
    sns.set_theme(style="whitegrid")

    # Custom color palette
    palette = {
        "0.65": "#1f77b4",
        "0.1": "#ff7f0e",
        "0.03": "#2ca02c"
    }

    # Plot
    plt.figure(figsize=(12,6))

    sns.lineplot(
        data=plot_df,
        x="DepthLabel",
        y="Abundance",
        hue="Filter",
        marker="o",
	markersize=10.0,
        palette=palette,
        linewidth=2.5,
        
    )
    
    # Replace numeric depths with labels
   
    plt.xlabel("Depth")
    plt.ylabel("Relative Abundance")
    plt.title(f"{phylum} by Depth and Filter Size")

    plt.legend(title="Filter Size")
    plt.tight_layout()

    outfile = f"{outprefix}.png"
    plt.savefig(outfile, dpi=300)
    plt.close()

    print(f"Saved {outfile}")

if __name__ == "__main__":
    main()
