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
matplotlib.use('TkAgg')

###Le fichier database.txt est le fichier de sortie produit par le script de sergey qui télécharge les données de PDB
filename2='output.txt'

###Lecture du fichier database.txt
with open(filename2) as input_data2:
    data2 = input_data2.readlines()

###FILTRAGE
data_f2=[line.split(' ') for line in data2]
##Supprime les séquences ne correspondant pas à des ARN
data_f2b=[x for x in data_f2 if x[1]!='WARNING']

### 
dct2={line[0] : line[2].replace("\n","") for line in data_f2 if line[1]=='all_chains'}

##Supprime les duplicats de séquences
data_clean=list(set([a.replace("&", ".") for a in dct2.values()]))
print(len(data_clean))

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
