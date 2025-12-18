import json


def convert_json_to_csv(json_file, csv_file):
    """Converts a JSON file to a CSV file."""
    try:
        # Read and parse the JSON data from the input file
        with open(json_file, 'r') as file:
            json_data = json.load(file)

        # Create the CSV header from the keys of the first object
        csv_output = ','.join(json_data[0].keys())

        # Add rows for each JSON object
        for item in json_data:
            csv_output += f'\n{item["Name"]},{item["age"]},{item["birthyear"]}'

        # Write the CSV data to the output file
        with open(csv_file, 'w') as file:
            file.write(csv_output)

    except Exception as e:
        print(f'Error: {str(e)}')


if __name__ == '__main__':
    input_json_file = 'input.json'
    output_csv_file = 'output.csv'
    convert_json_to_csv(input_json_file, output_csv_file)
