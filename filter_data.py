# Lis les données du fichier database.txt
with open("database.txt", "r") as file:
    data = file.readlines()

# Initialise les variables pour stocker les données filtrées
filtered_data = []

# Parcourir les lignes des données
for line in data:
# Extraire les valeurs de molécule et all_chains de chaque ligne
    if "all_chains" in line:
        parts = line.strip().split()
        molecule = parts[0]
        all_chains = parts[2]

        # Divisez la valeur all_chains en chaînes individuelles
        chains = all_chains.split('&')

        if len(chains) == 1:
            filtered_data.append(f"{molecule} all_chains {chains[0]}\n")
        else:
            concatenated_chains = ''.join(chains)
            filtered_data.append(f"{molecule} all_chains {concatenated_chains}\n")

# Ecrire les données filtrées dans un nouveau fichier
with open("filtered_database.txt", "w") as outfile:
    outfile.writelines(filtered_data)
