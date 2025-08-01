import pandas as pd

# 1. Initial data and DataFrame creation
data = {
    'stu_id': [101, 102, 103, 104, 105, 106, 107, 108, 109, 102],
    'name': ['Ritesh', 'Barsha', 'Shantanu', 'Souvik', 'Koushik', 'Aritra',
             'Mita', 'Gita', 'Sita', 'Nita'],
    'age': [18, 19, 22, 20, 22, 17, 19, 23, 25, 35],
    'department': ['CS', 'CS', 'Management', 'CS', 'CS', 'CS', 'Finance',
                   'Management', 'Finance', 'Management'],
    'Fees': [60000, 85000, 55000, 92000, 115000, 62000, 150000,
             75000, 110000, 85000],
    'join_date': ['2022-03-12', '2023-07-09', '2023-01-11', '2018-11-11',
                  '2024-05-10', '2022-03-15', '2024-09-01', '2022-05-12',
                  '2023-02-01', '2024-07-01'],
    'city': ['Kolkata', 'Kolkata', 'Bankura', 'Kolkata', 'Malda', 'Siliguri',
             'Bankura', 'Siliguri', 'Malda', 'Malda']
}

df = pd.DataFrame(data)

# Clean up the 'name' column by stripping whitespace
df['name'] = df['name'].str.strip()

# 2. Write the initial DataFrame to a CSV file
df.to_csv('student.csv', index=False)
print("--- DataFrame successfully saved to student.csv ---")

# 3. Read the data from the CSV file
print("\n--- Reading data from student.csv ---")
df_read = pd.read_csv('student.csv')

# Convert 'join_date' column to datetime objects
df_read['join_date'] = pd.to_datetime(df_read['join_date'])

# Print the original DataFrame
print("\nOriginal DataFrame read from CSV:")
print(df_read)

# --- Filtering Operations ---
# 4. Filter by department 'CS' and city 'Kolkata'
print("\n\n--- Filter 1: Department is 'CS' AND City is 'Kolkata' ---")
filter1_df = df_read[(df_read['department'] == 'CS') & (df_read['city'] == 'Kolkata')]
print(filter1_df)

# 5. Filter by Fees between 70,000 and 90,000
print("\n\n--- Filter 2: Fees between 70,000 and 90,000 ---")
filter2_df = df_read[df_read['Fees'].between(70000, 90000)]
print(filter2_df)

# 6. Filter by join_date year 2023
print("\n\n--- Filter 3: Joined in the year 2023 ---")
filter3_df = df_read[df_read['join_date'].dt.year == 2023]
print(filter3_df)

# 7. Filter by city 'Kolkata' or 'Malda'
print("\n\n--- Filter 4: City is 'Kolkata' OR 'Malda' ---")
filter4_df = df_read[df_read['city'].isin(['Kolkata', 'Malda'])]
print(filter4_df)

# 8. Filter by Department other than 'CS'
print("\n\n--- Filter 5: Department is NOT 'CS' ---")
filter5_df = df_read[df_read['department'] != 'CS']
print(filter5_df)

# 9. Save the final filtered DataFrame to a new CSV file (with check)
if not filter3_df.empty:
    filter3_df.to_csv('filtered_students.csv', index=False)
    print("\n\n--- Final filter (Department != 'CS') saved to filtered_students.csv ---")
else:
    print("\n\n--- No data to save. Filtered DataFrame is empty. ---")
