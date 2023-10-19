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



