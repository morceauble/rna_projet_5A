import matplotlib as mpl
mpl.use('agg')  # Use the 'agg' backend for non-interactive use
import numpy as np
import matplotlib.pyplot as plt
from flask import Flask, render_template, request
import re
from io import BytesIO
import base64

app = Flask(__name__)

#expressions simples
def vintage_count_custom_motif(sequence, motif):
    count = len(re.findall(f'(?={re.escape(motif)})', sequence))
    return count
#expressions régulières(avec "\")
def future_count_custom_motif(sequence, motif):
    count = len(re.findall(f'(?={motif})', sequence))
    return count
def find_matching_parentheses(expression):
    stack_dict = {}  # Dictionnaire pour stocker les piles correspondant à chaque type de parenthèses
    matching_parentheses = []  # Liste pour stocker les paires de parenthèses correspondantes
    char_tab_ouvrant = ['(', '[', '{', '<', 'a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z']
    char_tab_fermant = [')', ']', '}', '>', 'A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M', 'N', 'O', 'P', 'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z']


    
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


def generate_plots(custom_motif, x_values, y_values):
    #-----------------first graph------------------------------#
    plt.figure()
    plt.scatter(x_values, y_values, color='#FF000055', marker='o')
    plt.xlabel('ARN Size')
    plt.ylabel('Number of Custom Motifs')
    plt.title(f'Scatter Plot of ARN with motif: {custom_motif}')
    plots = BytesIO()
    plt.savefig(plots, format='png')
    plt.close()  # Close the figure to start a new one
    plots.seek(0)


    #2nd graph
    plt.figure()
    plt.hist2d(x_values, y_values, norm=mpl.colors.LogNorm())
    plt.colorbar(label='Number of ARN with current motif (log10 base)')
    plt.xlabel(' ARN Size')
    plt.ylabel('Number of Custom Motifs')
    plt.title(f'Histogram plot of ARN with motif: {custom_motif}')
    plots2 = BytesIO()
    plt.savefig(plots2, format='png')
    plt.close()  # Close the figure to start a new one
    plots2.seek(0)

    #3rd graph
    plt.figure()
    #x:e^ et y: e^ avec colorbar: log=>meilleur graphique
    x_values2 = []
    y_values2 = []
    #enlève les 0 pour pas avoir d'error pour la fct log
    for a,b in zip (x_values, y_values):
        if a > 0 and b > 0:
            x_values2.append (a)
            y_values2.append (b)

    plt.hist2d([np.log10(x) for x in x_values2], [np.log10(y) for y in y_values2], norm=mpl.colors.LogNorm())
    plt.colorbar(label='Number of ARN with current motif (log10 base)')
    plt.xlabel(' ARN Size (log10 base)')
    plt.ylabel('Number of Custom Motifs (log10 base)')
    plt.title(f'Histogram plot of ARN with motif: {custom_motif}')
    plots3 = BytesIO()
    plt.savefig(plots3, format='png')
    plt.close()  # Close the figure to start a new one
    plots3.seek(0)

    return plots, plots2, plots3

@app.route('/')
def index():
    return render_template('index.html',custom_motif="")


@app.route('/', methods=['POST'])
def generate_plots_route():
    custom_motif = request.form['custom_motif']
    count_custom_motif = vintage_count_custom_motif
    expression_size = 0
    nombre_occurence_custom_motif = 0

    array_ID_ARN = []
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


    


    # Extract x and y values from array_ID_ARN
    x_values = [data_point.keys().__iter__().__next__() for data_point in array_ID_ARN]
    y_values = [data_point.values().__iter__().__next__() for data_point in array_ID_ARN]

    if any(y_values):  # Check if there is at least one non-zero value in y_values  
        plots, plots2, plots3 = generate_plots(custom_motif, x_values, y_values)

        # Convert BytesIO objects to base64 for rendering in HTML
        plots_base64 = base64.b64encode(plots.read()).decode('utf-8')
        plots2_base64 = base64.b64encode(plots2.read()).decode('utf-8')
        plots3_base64 = base64.b64encode(plots3.read()).decode('utf-8')
        return render_template('index.html', plots=plots_base64, plots2=plots2_base64, plots3=plots3_base64,custom_motif=custom_motif)
    else:
        no_motif_text = "There is no motif in this database."
        return render_template('index.html', no_motif_text=no_motif_text,custom_motif=custom_motif)


if __name__ == '__main__':
    app.run(debug=True)