# This is a sample Python script.
import pandas as pd


# Press Maj+F10 to execute it or replace it with your code.
# Press Double Shift to search everywhere for classes, files, tool windows, actions, and settings.

import numpy as np
from scipy.stats import gaussian_kde
import matplotlib.pyplot as plt
import matplotlib
import re
from itertools import chain
import plotly.express as px
import numpy as np
matplotlib.use('TkAgg')


# ###FILTRAGE
# data_f2=[line.split(' ') for line in data2]

# ### 
# dct2={line[0] : line[2].replace("\n","") for line in data_f2 if line[1]=='all_chains'}

# ##Supprime les duplicats de séquences
# data_clean=list(set([a.replace("&", ".") for a in dct2.values()]))
# print(len(data_clean))
#print(data_clean)

### Formattage des séquences de parenthèses sous forme de matching
def motzkin_number(sequence): ##Prends une séquence de parenthèses ouvrante et fermante et renvoie le chemin de Dyck correspondant
    j=0
    motzkin_path=[]
    for i in range(len(sequence)):
        if sequence[i]=='(' : j=j+1; motzkin_path.append(j)
        else : motzkin_path.append(j); j=j-1
    return motzkin_path


def matching(sequence): ##Renvoie les couples d'indices (i,j) de parenthèses ouvrantes '(' et fermantes ')'
    motzkin_path = motzkin_number(sequence)
    opened_parenthesis_indices = [x for x, v in enumerate(sequence) if v == '(']
    closed_parenthesis_indices = [x for x, v in enumerate(sequence) if v == ')']
    matched_parenthesis = [(i, j) for i in opened_parenthesis_indices for j in closed_parenthesis_indices if
                           j == motzkin_path.index(motzkin_path[i], i + 1)]
    return matched_parenthesis

# Read the data from the output.txt file
with open("output.txt", "r") as file:
    data = file.readlines()

# Initialize variables to store the filtered data
filtered_data = []
current_molecule = None
current_chains = []

# Iterate through the lines in the data
for line in data:
    # Extract the molecule and all_chains values from each line
    if "all_chains" in line:
        parts = line.strip().split()
        molecule = parts[0]
        all_chains = parts[-1]

        # Check if the molecule is made up of a single chain
        if "&" not in all_chains:
            current_molecule = molecule
            current_chains = [all_chains]
        else:
            # Split the all_chains value into individual chains
            chains = all_chains.split('&')
            if current_molecule == molecule:
                # Concatenate the chains for the same molecule
                current_chains.extend(chains)
            else:
                # Process the previous molecule and reset for the new molecule
                if current_chains:
                    if len(set(current_chains)) == 1:
                        filtered_data.append(f"{current_molecule} all_chains {current_chains[0]}\n")
                    else:
                        concatenated_chains = ''.join(current_chains)
                        filtered_data.append(f"{current_molecule} all_chains {concatenated_chains}\n")
                current_molecule = molecule
                current_chains = chains

# Process the last molecule
if current_molecule and current_chains:
    if len(set(current_chains)) == 1:
        filtered_data.append(f"{current_molecule} all_chains {current_chains[0]}\n")
    else:
        concatenated_chains = ''.join(current_chains)
        filtered_data.append(f"{current_molecule} all_chains {concatenated_chains}\n")

# Write the filtered data to a new file
with open("filtered_output.txt", "w") as outfile:
    outfile.writelines(filtered_data)



# Load the filtered data from "filtered_data.txt"
with open("filtered_data.txt", "r") as file:
    data = file.readlines()

# Remove points from sequences and transform them into matching pairs
matches = []
for line in data:
    parts = line.strip().split()
    molecule = parts[0]
    sequence = parts[-1]
    sequence = sequence.replace(".", "")  # Remove points
    matched_pairs = matching(sequence)
    matches.extend([(molecule, pair) for pair in matched_pairs])

# Create a histogram
matching_sizes = [len(pair) for _, pair in matches]
matching_counts = {size: matching_sizes.count(size) for size in set(matching_sizes)}
hist_data = {"Size (n)": list(matching_counts.keys()), "Number of RNAs": list(matching_counts.values())}
hist_fig = px.bar(hist_data, x="Size (n)", y="Number of RNAs", title="Histogram of Matching Sizes")
hist_fig.show()

# Create a density heatmap
motif_counts = {}
for size, matching_pairs in matching_counts.items():
    motif_counts[size] = [0]  # Initialize the count for each size

for molecule, pair in matches:
    size = len(pair)
    if size in motif_counts:
        motif_counts[size][0] += sequence.count("((.))")  # Count the motif ((.))

sizes = list(motif_counts.keys())
counts = [count[0] for count in motif_counts.values()]
heatmap_data = {"Size (n)": sizes, "Number of Motif Occurrences": counts}
heatmap_fig = px.density_heatmap(heatmap_data, x="Size (n)", y="Number of Motif Occurrences",
                                title="Density Heatmap of Motif Occurrences")
heatmap_fig.show()

