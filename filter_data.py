# Read the data from the test.txt file
with open("database.txt", "r") as file:
    data = file.readlines()

# Initialize variables to store the filtered data
filtered_data = []

# Iterate through the lines in the data
for line in data:
    # Extract the molecule and all_chains values from each line
    if "all_chains" in line:
        parts = line.strip().split()
        molecule = parts[0]
        all_chains = parts[2]

        # Split the all_chains value into individual chains
        chains = all_chains.split('&')

        if len(chains) == 1:
            filtered_data.append(f"{molecule} all_chains {chains[0]}\n")
        else:
            concatenated_chains = ''.join(chains)
            filtered_data.append(f"{molecule} all_chains {concatenated_chains}\n")

# Write the filtered data to a new file
with open("filtered_database.txt", "w") as outfile:
    outfile.writelines(filtered_data)
