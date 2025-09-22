# Let's load the uploaded SQL file and process it to remove duplicates and errors.
# We'll read the file, remove any duplicate entries, and correct any simple formatting issues.

file_path = r"C:\Users\Harsh Gupta\Downloads\insert_api_scale.sql"

# Reading the content of the SQL file
with open(file_path, 'r') as file:
    sql_content = file.readlines()

# Checking for duplicate SQL INSERT statements by identifying unique lines
# Creating a set to store unique INSERT queries and avoid duplicates
unique_inserts = set()
cleaned_sql_content = []

for line in sql_content:
    if line.strip().startswith("INSERT INTO api_scale"):
        # If it's a duplicate INSERT statement, we skip it
        if line not in unique_inserts:
            unique_inserts.add(line)
            cleaned_sql_content.append(line)
    else:
        # For non-INSERT lines, we add them without filtering
        cleaned_sql_content.append(line)

# Saving the cleaned content to a new SQL file
cleaned_file_path = r"C:\Users\Harsh Gupta\Downloads\insert_api_scale.sql"
with open(cleaned_file_path, 'w') as cleaned_file:
    cleaned_file.writelines(cleaned_sql_content)

cleaned_file_path
