import matplotlib.pyplot as plt
import csv
import pandas as pd
import plotly.express as px
import numpy as np

def find_matching_parentheses(expression):
    stack_dict = {}  # Dictionnaire pour stocker les piles correspondant à chaque type de parenthèses
    matching_parentheses = []  # Liste pour stocker les paires de parenthèses correspondantes
    char_tab_ouvrant = ['(','[','{','<']
    char_tab_fermant = [')',']','}','>']

    
    for i, char in enumerate(expression):
        for j in range(len(char_tab_ouvrant)):
            if char == char_tab_ouvrant[j]:  # Si le caractère est une parenthèse ouvrante
                if char not in stack_dict:  # Si le type de parenthèses n'a pas encore de pile
                    stack_dict[char] = []  # Créer une pile vide pour ce type de parenthèses
                stack_dict[char].append(i + 1)  # Empiler l'indice actuel dans la pile correspondante

            elif char == char_tab_fermant[j]:  # Si le caractère est une parenthèse fermante
                if char_tab_ouvrant[j] in stack_dict:  # Si c'est une parenthèse et qu'il existe une pile correspondante
                    open_index = stack_dict[char_tab_ouvrant[j]].pop()  # Dépiler l'indice ouvrant correspondant
                    matching_parentheses.append((open_index, i + 1))  # Ajouter une paire correspondante
                

    return matching_parentheses  # Retourner la liste des paires de parenthèses correspondantes

def count_custom_motif(expression, motif):
    count = 0
    motif_length = len(motif)
    i = 0

    while i < len(expression):
        found_motif = True

        for j in range(motif_length):
            if i + j >= len(expression) or expression[i + j] != motif[j]:
                found_motif = False
                break

        if found_motif:
            count += 1
            i += 1 
        else:
            i += 1

    return count


def plot_hist():
    # Create and display the histogram
    plt.bar(sizes, counts)
    plt.xlabel('Expression Size')
    plt.ylabel('Number of Expressions')
    plt.title('Expression Size Histogram')
    plt.show()

# Create and display the histograms

def plot_logloghist(x, bins):
    hist, bins = np.histogram(x, bins=bins)
    logbins = np.logspace(np.log10(bins[0]),np.log10(bins[-1]),len(bins))
    plt.hist(x, bins=logbins)
    plt.xscale('log')
    plt.yscale('log')
    plt.xlabel('Expression Size')
    plt.ylabel('Number of Expressions')
    plt.title('Expression Size Histogram log/log')
    plt.show()

def plot_logYhist():
    # Create and display the histogram with a logarithmic y-axis
    plt.hist(sizes, bins=10)  # You can adjust the number of bins as needed
    plt.xlabel('Expression Size')
    plt.ylabel('Logarithm of Number of Expressions')
    plt.title('Expression Size Histogram with Logarithmic Y-Axis')
    plt.yscale('log')  # Set the y-axis to logarithmic scale
    plt.show()

# Initialize a dictionary to count expressions of each size
expression_sizes = {}
custom_motif_sizes = {}
custom_motif = "(())"
sizeliste = []
# Open the file for reading
with open("filtered_database.txt", "r") as file:
    data = []
    for line in file:
        expression = line.strip()  # Remove leading/trailing whitespace
        expression = expression.replace(".", "")  # Remove "."
        matching_parentheses = find_matching_parentheses(expression)
        data.append(matching_parentheses)
        expression_size = len(expression)
        sizeliste.append(expression_size)
        custom_motif_count = count_custom_motif(expression, custom_motif)
        if expression_size in expression_sizes:
            expression_sizes[expression_size] += 1
            custom_motif_sizes[expression_size] += custom_motif_count
        else:
            expression_sizes[expression_size] = 1
            custom_motif_sizes[expression_size] = custom_motif_count

# Prepare data for the histogram
sizes = list(expression_sizes.keys())
counts = list(expression_sizes.values())


# Sort the data by expression size
sorted_data = sorted(expression_sizes.items(), key=lambda x: x[0])

# Save the sorted data to a CSV file
with open("expression_sizes.csv", mode='w', newline='') as csv_file:
    writer = csv.writer(csv_file)
    writer.writerow(["Expression Size", "Number of Expressions"])
    for size, count in sorted_data:
        writer.writerow([size, count])

# plot_hist()
# plot_logYhist()
# plot_logloghist(sizeliste, 25)

# Subtract 16("all_chains" + nom arn") from each number pair in matching parentheses
for i, matching_parentheses in enumerate(data):
    modified_matching_parentheses = [(x - 16, y - 16) for x, y in matching_parentheses]
    data[i] = modified_matching_parentheses

#Print the modified matching parentheses for each expression
    # for i, matching_parentheses in enumerate(data):
    #     print(f"Modified matching parentheses for expression {i + 1}:")
    #     matching_parentheses.sort()
    #     for match in matching_parentheses:
    #         print(f"({match[0]},{match[1]})", end=' ')
    #     print()



# Create a DataFrame with the data
data = {
    'Expression Size': sizes,
    'Custom Motif Count': list(custom_motif_sizes.values()),
    'Count': counts
}
df = pd.DataFrame(data)

# Define a custom color scale to have a better color visual
#0.025 environ 50/2000 pour mieux voir les très petites valeurs(avec 2000 le max de 'sum of Count')
custom_color_scale = [(0, 'blue'), (0.025, 'green'),(0.4,'yellow'),(1, 'red')]

# Create the density heatmap using Plotly Express
fig = px.density_heatmap(df, x="Expression Size", y="Custom Motif Count", z="Count", color_continuous_scale=custom_color_scale)

# Set the title
fig.update_layout(title='Density Heatmap')

# Show the heatmap
fig.show()