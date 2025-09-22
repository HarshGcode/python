import pandas as pd

print("Script Started")
try:
    # Load the new CSV file
    file_path = r"C:\Users\Harsh Gupta\OneDrive\Desktop\Property scrape and showcase copy\Property scrape and showcase copy\kolkata_API_data.csv"
    data = pd.read_csv(file_path)

    # Display the first few rows to understand the structure
    print(data.head())

except FileNotFoundError:
    print(f"File not found: {file_path}")
except Exception as e:
    print(f"An error occurred: {e}")

print("Script Ended")


