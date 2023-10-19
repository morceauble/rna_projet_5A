import plotly.express as px
import numpy as np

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


# Load the filtered data from "filtered_output.txt"
with open("filtered_output.txt", "r") as file:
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
