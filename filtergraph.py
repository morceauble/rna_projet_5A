import plotly.express as px
import numpy as np
import re
import pandas as pd
import matplotlib.pyplot as plt
import csv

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


# expression = "(()<)>([){[]]}<>"
# matching_parentheses = find_matching_parentheses(expression)

# print("Input expression:", expression)
# print("Matching parentheses:")
# matching_parentheses.sort()
# for match in matching_parentheses:
#     print(f"({match[0]},{match[1]})", end=' ')



# Initialize a dictionary to count expressions of each size
expression_sizes = {}

# Open the file for reading
with open("filtered_database.txt", "r") as file:
    data = []
    for line in file:
        expression = line.strip()  # Remove leading/trailing whitespace
        expression = expression.replace(".", "")  # Remove "."
        matching_parentheses = find_matching_parentheses(expression)
        data.append(matching_parentheses)
        expression_size = len(expression)
        if expression_size in expression_sizes:
            expression_sizes[expression_size] += 1
        else:
            expression_sizes[expression_size] = 1




# Prepare data for the histogram
sizes = list(expression_sizes.keys())
counts = list(expression_sizes.values())


# # Save the expression sizes and counts to a text file
# with open("expression_sizes.txt", "w") as output_file:
#     output_file.write("Expression Size\tNumber of Expressions\n")
#     for size, count in expression_sizes.items():
#         output_file.write(f"{size}\t{count}\n")

# Sort the data by expression size
sorted_data = sorted(expression_sizes.items(), key=lambda x: x[0])

# Save the sorted data to a CSV file
with open("expression_sizes.csv", mode='w', newline='') as csv_file:
    writer = csv.writer(csv_file)
    writer.writerow(["Expression Size", "Number of Expressions"])
    for size, count in sorted_data:
        writer.writerow([size, count])

# Create and display the histogram
plt.bar(sizes, counts)
plt.xlabel('Expression Size')
plt.ylabel('Number of Expressions')
plt.title('Expression Size Histogram')
plt.show()


# Subtract 16 from each number pair in matching parentheses
for i, matching_parentheses in enumerate(data):
    modified_matching_parentheses = [(x - 16, y - 16) for x, y in matching_parentheses]
    data[i] = modified_matching_parentheses

# Print the modified matching parentheses for each expression
#commented for now, decommented if necessary
        # for i, matching_parentheses in enumerate(data):
        #     print(f"Modified matching parentheses for expression {i + 1}:")
        #     matching_parentheses.sort()
        #     for match in matching_parentheses:
        #         print(f"({match[0]},{match[1]})", end=' ')
        #     print()