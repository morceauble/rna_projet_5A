import numpy as np
import seaborn as sns
import matplotlib.pyplot as plt
import re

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

#expressions simples
def vintage_count_custom_motif(sequence, motif):
    count = len(re.findall(f'(?={re.escape(motif)})', sequence))
    return count
#expressions régulières(avec "\")
def future_count_custom_motif(sequence, motif):
    count = len(re.findall(f'(?={motif})', sequence))
    return count

count_custom_motif = vintage_count_custom_motif

expression_size = 0
nombre_occurence_custom_motif = 0

array_ID_ARN = []

custom_motif = "()"
# Open the file for reading
with open("filtered_database.txt", "r") as file:
    data = []
    for line in file:
        expression = line.strip()  # Remove leading/trailing whitespace
        expression = expression.replace(".", "")  # Remove "."
        expression = expression[16:]# Remove characters at indices 0 to 15


        matching_parentheses = find_matching_parentheses(expression)
        data.append(matching_parentheses)

        expression_size = len(expression)
        nombre_occurence_custom_motif = count_custom_motif(expression, custom_motif)
        
        ID_ARN = {}

        ID_ARN[expression_size] = nombre_occurence_custom_motif
        array_ID_ARN.append(ID_ARN)



#-----------------first graph------------------------------#

#graphiques points dégradés, bien

# Extract x and y values from array_ID_ARN
x_values = [data_point.keys().__iter__().__next__() for data_point in array_ID_ARN]
y_values = [data_point.values().__iter__().__next__() for data_point in array_ID_ARN]

# Create a scatter plot
plt.scatter(x_values, y_values, color='#FF000055', marker='o')

# Get the axis limits from the first plot
x_limit = plt.gca().get_xlim()
y_limit = plt.gca().get_ylim()

# Set the labels and title
plt.xlabel('ARN Size')
plt.ylabel('Number of Custom Motifs')
plt.title(f'Scatter Plot of ARN with motif: {custom_motif}')

# Show the plot
plt.show()

#-----------------second graph------------------------------#


#graphique on voit rien

# Define the range and number of bins for x and y
x_range = x_limit
y_range = y_limit
num_bins = 20

# Create a 2D histogram
hist, x_edges, y_edges = np.histogram2d(x_values, y_values, bins=[num_bins, num_bins], range=[x_range, y_range])

# Create a meshgrid for plotting
x_centers = (x_edges[:-1] + x_edges[1:]) / 2
y_centers = (y_edges[:-1] + y_edges[1:]) / 2
X, Y = np.meshgrid(x_centers, y_centers)

# Plot the heatmap
plt.pcolormesh(X, Y, hist.T, cmap='viridis')
plt.colorbar(label='Number of ARN with current motif')
plt.xlabel('ARN Size')
plt.ylabel('Occurrence number of custom motif')
plt.title(f'2D Histogram of ARN with motif: {custom_motif}')
plt.show()


import matplotlib as mpl
import matplotlib.pylab as plt
#x: normal et y: normal, colorbar: normal =>graphique on voit rien
par = plt.hist2d(x_values, y_values)
plt.colorbar()
plt.show()

#x: normal et y: normal, colorbar: log =>graphique mieux


par = plt.hist2d(x_values, y_values, norm=mpl.colors.LogNorm())
plt.colorbar()
plt.show()

from math import log
#x:e^ et y: e^ avec colorbar: log=>meilleur graphique
x_values2 = []
y_values2 = []
#enlève les 0 pour pas avoir d'error pour la fct log
for a,b in zip (x_values, y_values):
  if a > 0 and b > 0:
      x_values2.append (a)
      y_values2.append (b)

par = plt.hist2d([log(x,10) for x in x_values2], [log(y,10) for y in y_values2], norm=mpl.colors.LogNorm())
plt.colorbar()
plt.show()