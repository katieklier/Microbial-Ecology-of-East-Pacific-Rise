import matplotlib.pyplot as plt
import numpy as np
from matplotlib.colors import to_rgb

def make_legend(output_file):

    # -----------------------------
    # Category colors (same as plot)
    # -----------------------------
    category_color = {
        "Amino acid utilization": "#5e3975",
        "Fatty acid degradation": "#ff7f0e",
        "Aromatics degradation": "#73d98b",
        "Complex carbon degradation": "#4c6e4b",
        "Fermentation": "#67bdba",
        "C1 metabolism": "#8c564b",
        "Carbon fixation": "#e377c2",
        "Nitrogen cycling": "#db8cdb",
        "Sulfur cycling": "#bcbd22",
        "Oxidative phosphorylation": "#17becf",
        "Oxygen metabolism": "#ffbb78",
        "Other metal cycling": "#98df8a",
        "Iron cycling": "#ff9896",
    }

    fig, ax = plt.subplots(figsize=(10, 6))

    # -----------------------------
    # Color legend (categories)
    # -----------------------------
    y_positions = np.arange(len(category_color))[::-1]

    for i, (cat, color) in enumerate(category_color.items()):
        rgb = np.array(to_rgb(color))

        ax.scatter(
            0, y_positions[i],
            s=200,
            facecolors=rgb,
            edgecolors=rgb
        )

        ax.text(
            0.3, y_positions[i],
            cat,
            va='center',
            fontsize=12
        )

    # -----------------------------
    # Fill legend (percent presence)
    # -----------------------------
    fill_y = -2  # position below category legend

    base_rgb = np.array([0.3, 0.3, 0.3])  # neutral color for fill demo

    # 0%
    ax.scatter(-1.5, fill_y, s=200,
               facecolors="white",
               edgecolors=base_rgb,
               linewidths=1.5)
    ax.text(-1.2, fill_y, "0%", va='center', fontsize=12)

    # <40%
    light_fill = 0.7 * np.array([1, 1, 1]) + 0.3 * base_rgb
    ax.scatter(-1.5, fill_y - 1, s=200,
               facecolors=light_fill,
               edgecolors=base_rgb,
               linewidths=1.5)
    ax.text(-1.2, fill_y - 1, "<40%", va='center', fontsize=12)

    # ≥40%
    ax.scatter(-1.5, fill_y - 2, s=200,
               facecolors=base_rgb,
               edgecolors=base_rgb)
    ax.text(-1.2, fill_y - 2, "≥40%", va='center', fontsize=12)

    # -----------------------------
    # Clean up
    # -----------------------------
    ax.set_xlim(-2, 3)
    ax.set_ylim(fill_y - 3, len(category_color))

    ax.axis('off')

    plt.tight_layout()
    plt.savefig(output_file, dpi=300, bbox_inches='tight')
    plt.close()


if __name__ == "__main__":
    make_legend("legend.png")
