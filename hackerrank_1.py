import pandas as pd
import matplotlib.pyplot as plt
from tkinter import Tk
from tkinter.filedialog import askopenfilename

# Open a file dialog to select the CSV file
Tk().withdraw()  # Hide the root window
file_path = askopenfilename(title="Select CSV File", filetypes=[("CSV files", "*.csv")])

# Read the CSV file
try:
    df = pd.read_csv(file_path)
    print("CSV file loaded successfully!")
    print("Columns in CSV:", df.columns.tolist())

    # Plotting (example: first two numerical columns)
    numeric_cols = df.select_dtypes(include=['float64', 'int64']).columns

    if len(numeric_cols) >= 2:
        x = df[numeric_cols[0]]
        y = df[numeric_cols[1]]

        plt.figure(figsize=(10, 6))
        plt.plot(x, y, marker='o')
        plt.title(f"{numeric_cols[1]} vs {numeric_cols[0]}")
        plt.xlabel(numeric_cols[0])
        plt.ylabel(numeric_cols[1])
        plt.grid(True)
        plt.show()
    else:
        print("Not enough numeric columns to plot.")
except Exception as e:
    print("Error reading CSV file:", e)
