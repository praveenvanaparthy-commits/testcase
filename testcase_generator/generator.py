def generate_test_cases(parsed_data):
    """
    Generates test cases from parsed data.
    """
    test_cases = []
    for idx, item in enumerate(parsed_data):
        test_cases.append(f"Test case {idx+1}: Validate '{item}'")
    return test_cases