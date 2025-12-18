import json
import xmltodict

# Define the paths for the input XML file and output JSON file
input_xml_path = 'input.xml'
output_json_path = 'output.json'

# Open and parse the XML file
with open(input_xml_path) as xml_file:
    xml_content = xml_file.read()
    parsed_data = xmltodict.parse(xml_content)

# Convert the parsed data to JSON format
json_data = json.dumps(parsed_data, indent=4)

# Write the JSON data to the output file
with open(output_json_path, 'w') as json_file:
    json_file.write(json_data)
