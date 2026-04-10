import pandas as pd
import matplotlib.pyplot as plt
import sys
import numpy as np
from matplotlib.colors import to_rgb


def plot_percent_presence_by_category(input_file, output_file):

    # -----------------------------
    # Gene → category mapping
    # -----------------------------
    gene_category = {
        "phosphoserine aminotransferase": "Amino acid utilization",
        "ornithine/acetylornithine aminotransferase": "Amino acid utilization",
        "branched-chain amino acid aminotransferase": "Amino acid utilization",
        "aspartate/tyrosine/aromatic aminotransferase": "Amino acid utilization",
        "histidinol-phosphate/aromatic aminotransferase": "Amino acid utilization",

        "acyl-CoA dehydrogenase": "Fatty acid degradation",

        "ubiX": "Aromatics degradation",
        "bcrC/B/D": "Aromatics degradation",
        "catA": "Aromatics degradation",

        "beta-glucuronidase": "Complex carbon degradation",
        "beta-galactosidase": "Complex carbon degradation",
        "isoamylase": "Complex carbon degradation",
        "hexosaminidase": "Complex carbon degradation",
        "cellulase": "Complex carbon degradation",
        "arabinosidase": "Complex carbon degradation",
        "alpha-L-rhamnosidase": "Complex carbon degradation",
        "beta-xylosidase": "Complex carbon degradation",
        "beta-mannosidase": "Complex carbon degradation",
        "alpha-amylase": "Complex carbon degradation",
        "glucoamylase": "Complex carbon degradation",
        "pullulanase": "Complex carbon degradation",
        "chitinase": "Complex carbon degradation",
        "beta-glucosidase": "Complex carbon degradation",

        "porA": "Fermentation",
        "pta": "Fermentation",
        "acs": "Fermentation",
        "ldh": "Fermentation",
        "acdA": "Fermentation",
        "acdK": "Fermentation",
        "ack": "Fermentation",

        "mxaF": "C1 metabolism",
        "fghA": "C1 metabolism",
        "frmA": "C1 metabolism",
        "fdoG/H": "C1 metabolism",
        "fdwB": "C1 metabolism",
        "coxS/M/L": "C1 metabolism",
        "fae": "C1 metabolism",
        "mauA/B": "C1 metabolism",
        "mycoS_dep_FDH": "C1 metabolism",
        "fdhA/B": "C1 metabolism",
        "mmoB": "C1 metabolism",
        "fdoH": "C1 metabolism",
        "fdoW": "C1 metabolism",
        "fdhA": "C1 metabolism",
        "fdhB": "C1 metabolism",
        "coxS": "C1 metabolism",
        "coxM": "C1 metabolism",
        "coxL": "C1 metabolism",
        "fdoG": "C1 metabolism",

        "Rubisco_Form_I": "Carbon fixation",
        "Rubisco_Form_II": "Carbon fixation",
        "cdhD/E": "Carbon fixation",
        "cooS": "Carbon fixation",
        "aclA/B": "Carbon fixation",
      
    
        "nxrA/B": "Nitrogen cycling",
        "napA/B": "Nitrogen cycling",
        "narG/H": "Nitrogen cycling",
        "nirS/K": "Nitrogen cycling",
        "amoA/B/C": "Nitrogen cycling",
        "ureA/B/C": "Nitrogen cycling",
        "nirB/D": "Nitrogen cycling",
        "nrfH/A": "Nitrogen cycling",
        "norB/C": "Nitrogen cycling",
        "nosD/Z": "Nitrogen cycling",
        "hzoA": "Nitrogen cycling",
        "hzsA": "Nitrogen cycling",
        "amoA": "Nitrogen cycling",
        "amoB": "Nitrogen cycling",
        "amoC": "Nitrogen cycling",
        "narG": "Nitrogen cycling",
        "narH": "Nitrogen cycling",
        "nrfH": "Nitrogen cycling",
        "nrfA": "Nitrogen cycling",
        "nirB": "Nitrogen cycling",
        "nirD": "Nitrogen cycling",
        "ureA": "Nitrogen cycling",
        "ureB": "Nitrogen cycling",
        "ureC": "Nitrogen cycling",
        "nrfD": "Nitrogen cycling",
        

        "dsrA/B": "Sulfur cycling",
        "dsrA": "Sulfur cycling",
        "dsrB": "Sulfur cycling",
        "sdo": "Sulfur cycling",
        "aprA": "Sulfur cycling",
        "sat": "Sulfur cycling",
        "soxB": "Sulfur cycling",
        "soxY": "Sulfur cycling",
        "soxC": "Sulfur cycling",
        "phsA": "Sulfur cycling",

        "nuoA/B/C": "Oxidative phosphorylation",
        "sdhC/D": "Oxidative phosphorylation",
        "atpA/D_F-type": "Oxidative phosphorylation",
        "atpA/B_V/A-type": "Oxidative phosphorylation",
        "petA/B": "Oxidative phosphorylation",
        

        "coxB/C/D": "Oxygen metabolism",
        "ccoP": "Oxygen metabolism",
        "cydA": "Oxygen metabolism",

        "arsC_grx": "Other metal cycling",
    	"arsM": "Other metal cycling",
        "YgfK": "Other metal cycling",
        "pcrA/B": "Other metal cycling",
        "cld": "Other metal cycling",
        "arrA": "Other metal cycling",
        "arxA": "Other metal cycling",
        "aioA": "Other metal cycling",
        "ygfM": "Other metal cycling",
        "xdhD": "Other metal cycling",

        "Cyc1": "Iron cycling",
        "FoxZ": "Iron cycling",
        "FoxE": "Iron cycling",
        "FoxY": "Iron cycling",
        "DmkA": "Iron cycling",
        "Ndh2": "Iron cycling",
        "DmkB": "Iron cycling",
        "DFE_0451": "Iron cycling",
        "DFE_0463": "Iron cycling",
        "FmnA": "Iron cycling",
        "EetA": "Iron cycling",
        "EetB": "Iron cycling",
        "FmnB": "Iron cycling"
       
    }

    # -----------------------------
    # Category → base color
    # -----------------------------
    category_color = {
        "Amino acid utilization": "#5e3975",
        "Fatty acid degradation": "#ff7f0e",
        "Aromatics degradation": "#73d98b",
        "Complex carbon degradation": "#4c6e4b",
        "Fermentation": "#67bdba",
        "C1 metabolism": "#8c564b",
        "Carbon fixation": "#9353FF",
        "Nitrogen cycling": "#db8cdb",
        "Sulfur cycling": "#bcbd22",
        "Oxidative phosphorylation": "#17becf",
        "Oxygen metabolism": "#ffbb78",
        "Other metal cycling": "#98df8a",
        "Iron cycling": "#ff9896",
    }

    # -----------------------------
    # Load data
    # -----------------------------
    df = pd.read_csv(input_file, sep="\t")
    df = df.set_index("Gene")

    # Convert to binary (robust)
    df_binary = df.applymap(
        lambda x: 1 if str(x).strip().lower() == "present" else 0
    )

    total_genomes = df_binary.shape[1]
    percent_presence = df_binary.sum(axis=1) / total_genomes

    genes = df.index.tolist()
    n_genes = len(genes)

    # -----------------------------
    # Build RGB color matrix
    # -----------------------------
    color_matrix = np.ones((1, n_genes, 3))

    for i, gene in enumerate(genes):

        if gene not in gene_category:
            continue

        category = gene_category[gene]

        if category not in category_color:
            continue

        base_rgb = np.array(to_rgb(category_color[category]))
        percent = percent_presence.loc[gene]

    # -----------------------------
    # Plot
    # -----------------------------
      # -----------------------------
    # Plot (circle-based)
    # -----------------------------
    fig, ax = plt.subplots(figsize=(28, 5))

    x_positions = np.arange(n_genes)
    y_positions = np.zeros(n_genes)

    for i, gene in enumerate(genes):

        if gene not in gene_category:
            continue

        category = gene_category[gene]

        if category not in category_color:
            continue

        base_rgb = np.array(to_rgb(category_color[category]))
        percent = percent_presence.loc[gene]

        # --- Define fill behavior ---
        if percent == 0:
            facecolor = "white"
            edgecolor = base_rgb
            linewidth = 1.5

        elif percent <= 0.4:
            # light fill (blend with white)
            facecolor = 0.7 * np.array([1, 1, 1]) + 0.3 * base_rgb
            edgecolor = base_rgb
            linewidth = 1.5

    
        else:
            facecolor = base_rgb
            edgecolor = base_rgb
            linewidth = 1.0

        ax.scatter(
            x_positions[i],
            y_positions[i],
            s=1200,  # circle size (adjust if needed)
            facecolors=facecolor,
            edgecolors=edgecolor,
            linewidths=linewidth
        )

    # Axis formatting
    ax.set_xticks(x_positions)
    ax.set_xticklabels(
        genes,
        rotation=60,
        ha="left",
        rotation_mode="anchor",
        fontsize=16,
    )
    ax.xaxis.tick_top()
    ax.tick_params(axis='x', pad=-10)

    ax.set_yticks([])
    ax.set_xlim(-0.5, n_genes - 0.5)
    ax.set_ylim(-.5, .5)

    ax.set_title("Percent of Genomes Encoding Each Gene", pad=10, fontsize=18)

    # Remove box (spines)
    for spine in ax.spines.values():
   		spine.set_visible(False)

	# Optional: remove tick marks but keep labels
    ax.tick_params(axis='x', length=0)
  
   	 
    plt.tight_layout()
    plt.savefig(output_file, dpi=300)
    plt.close()

if __name__ == "__main__":
    if len(sys.argv) != 3:
        print("Usage: python script.py <input_file.txt> <output_file.png>")
    else:
        plot_percent_presence_by_category(sys.argv[1], sys.argv[2])
