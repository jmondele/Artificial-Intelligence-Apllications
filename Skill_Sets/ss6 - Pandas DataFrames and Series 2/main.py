# main.py

print('Program Name: Titanic Data Analysis')
print('Developer: Jose Mon')
print('Requirements:')
print('1. Load and analyze Titanic data using Pandas.')
print('2. Perform filtering, counting, and logical operations.')
print(' 3. Work with Series and DataFrames.')


from titanic_functions import *

# Load dataset
df = load_data("titanic.csv")

# Display pandas version and dataframe preview
show_pandas_version()
display_data(df)

# Print total number of passengers
print_total_passengers(df)

# Total number perished
print_total_perished(df)

# Total males perished
print_total_males_perished(df)

# Percentage of perished who were male
print_percentage_males_perished(df)

# Passengers older than 70 or younger than 5
print_age_extremes_count(df)

# Unique home countries
print_unique_countries(df)

# Unique countries excluding England and France
print_unique_excluding(df, ["England", "France"])
