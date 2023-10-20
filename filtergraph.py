import plotly.express as px
import numpy as np
import re
import pandas as pd

### Formattage des séquences de parenthèses sous forme de matching
def dyck_number(sequence): ##Prends une séquence de parenthèses ouvrante et fermante et renvoie le chemin de Dyck correspondant
    j=0
    motzkin_path=[]
    for i in range(len(sequence)):
        #a changer pour faire un tableau de valeurs possibles (, [, {, < etc...
        if sequence[i]=='(' : j=j+1; motzkin_path.append(j)
        else : motzkin_path.append(j); j=j-1
    return motzkin_path


def matching(sequence): ##Renvoie les couples d'indices (i,j) de parenthèses ouvrantes '(' et fermantes ')'
    dyck_path = dyck_number(sequence)
    opened_parenthesis_indices = [x for x, v in enumerate(sequence) if v == '(']
    closed_parenthesis_indices = [x for x, v in enumerate(sequence) if v == ')']
    matched_parenthesis = [(i, j) for i in opened_parenthesis_indices for j in closed_parenthesis_indices if
                           j == dyck_path.index(dyck_path[i], i + 1)]
    return matched_parenthesis

# Define a function to count motif occurrences and create a density heatmap and histogram
def count_and_visualize_motif(data_file, motif_pattern):
    # Load the filtered data from the given file
    with open(data_file, "r") as file:
        data = file.readlines()

    # Create a list to store matching sizes
    matching_sizes = []

    # Process the data and count matching sizes
    for line in data:
        parts = line.strip().split()
        sequence = parts[-1]
        sequence = sequence.replace(".", "")  # Remove points
        matches = re.finditer(motif_pattern, sequence)
        for match in matches:
            #match regesp
            size = len(sequence)
            matching_sizes.append(size)

    # Create a DataFrame
    df = pd.DataFrame({'Size (n)': matching_sizes})

    # Create the density heatmap
    heatmap_fig = px.density_heatmap(df, x="Size (n)", title=f"Density Heatmap of Motif Occurrences for {motif_pattern}")

    # Create a histogram
    histogram_fig = px.histogram(df, x="Size (n)", title=f"Histogram of Matching Sizes for {motif_pattern}")

    # Show both the density heatmap and the histogram
    heatmap_fig.show()
    histogram_fig.show()

# Define the motif pattern
motif_pattern = r"\[\]"

# Specify the path to your filtered data file
data_file = "filtered_data.txt"

# Call the function to count and visualize motif occurrences and matching sizes
count_and_visualize_motif(data_file, motif_pattern)
