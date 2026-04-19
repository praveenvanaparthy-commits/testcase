import os
import sys
from testcase_generator.parser import parse_input
from testcase_generator.generator import generate_test_cases

def read_input(input_folder):
    files = [f for f in os.listdir(input_folder) if os.path.isfile(os.path.join(input_folder, f))]
    data = []
    for file in files:
        with open(os.path.join(input_folder, file), 'r', encoding='utf-8') as f:
            data.append(f.read())
    return data

def write_output(output_folder, test_cases):
    os.makedirs(output_folder, exist_ok=True)
    output_path = os.path.join(output_folder, 'test_cases.txt')
    with open(output_path, 'w', encoding='utf-8') as f:
        for case in test_cases:
            f.write(case + '\n')
    print(f"Test cases written to {output_path}")

def main():
    input_folder = 'input'
    output_folder = 'output'
    input_data = read_input(input_folder)
    if not input_data:
        print(f"No input files found in {input_folder}/")
        sys.exit(1)
    # Parse all input files and aggregate parsed data
    parsed_data = []
    for text in input_data:
        parsed_data.extend(parse_input(text))
    test_cases = generate_test_cases(parsed_data)
    write_output(output_folder, test_cases)

if __name__ == '__main__':
    main()
