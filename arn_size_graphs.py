import csv
import matplotlib.pyplot as plt

# Create and display the histograms

def plot_hist():
    # Create and display the histogram
    plt.bar(sizes, counts)
    plt.xlabel('Expression Size')
    plt.ylabel('Number of Expressions')
    plt.title('Expression Size Histogram')
    plt.show()



def plot_logYhist():
    # Create and display the histogram with a logarithmic y-axis
    plt.hist(sizes, bins=10)  # You can adjust the number of bins as needed
    plt.xlabel('Expression Size')
    plt.ylabel('Logarithm of Number of Expressions')
    plt.title('Expression Size Histogram with Logarithmic Y-Axis')
    plt.yscale('log')  # Set the y-axis to logarithmic scale
    plt.show()


expression_sizes = {}
sizeliste = []

# Open the file for reading
with open("filtered_database.txt", "r") as file:
    for line in file:
        expression = line.strip()  # Remove leading/trailing whitespace
        expression = expression.replace(".", "")  # Remove "."
        expression = expression[16:]# Remove characters at indices 0 to 15
        expression_size = len(expression)

        sizeliste.append(expression_size)

        if expression_size in expression_sizes:
            expression_sizes[expression_size] += 1
        else:
            expression_sizes[expression_size] = 1
        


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

plot_hist()
plot_logYhist()