import glob
import pandas as pd

# Define the file extension to search for
file_extension = 'csv'

# Get a list of all CSV files in the current directory
csv_files = [filename for filename in glob.glob(f'*.{file_extension}')]

# Check if there are any CSV files to merge
if csv_files:
    # Combine all CSV files into a single DataFrame
    merged_dataframe = pd.concat([pd.read_csv(file) for file in csv_files])

    # Save the merged DataFrame to a new CSV file
    merged_dataframe.to_csv("merged_output.csv", index=False, encoding='utf-8-sig')
    print(f"Successfully merged {len(csv_files)} files into 'merged_output.csv'.")
else:
    print("No CSV files found to merge.")
