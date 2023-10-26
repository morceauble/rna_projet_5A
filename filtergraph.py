import plotly.express as px
import numpy as np
import re
import pandas as pd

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


expression = "(()<)>([){[]]}<>"
matching_parentheses = find_matching_parentheses(expression)

print("Input expression:", expression)
print("Matching parentheses:")
matching_parentheses.sort()
for match in matching_parentheses:
    print(f"({match[0]},{match[1]})", end=' ')

# Open the file for reading
with open("filtered_database.txt", "r") as file:
    data = []
    for line in file:
        expression = line.strip()  # Remove leading/trailing whitespace
        expression = expression.replace(".", "")  # Remove "."
        matching_parentheses = find_matching_parentheses(expression)
        data.append(matching_parentheses)

# Subtract 16 from each number pair in matching parentheses
for i, matching_parentheses in enumerate(data):
    modified_matching_parentheses = [(x - 16, y - 16) for x, y in matching_parentheses]
    data[i] = modified_matching_parentheses

# Print the modified matching parentheses for each expression
for i, matching_parentheses in enumerate(data):
    print(f"Modified matching parentheses for expression {i + 1}:")
    matching_parentheses.sort()
    for match in matching_parentheses:
        print(f"({match[0]},{match[1]})", end=' ')
    print()