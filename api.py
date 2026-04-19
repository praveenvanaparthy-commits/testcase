from testcase_generator.api import app

@app.post("/generate-test-cases")
def generate_cases(data: InputData):
    parsed = parse_input(data.text)
    test_cases = generate_test_cases(parsed)
    return {"test_cases": test_cases}
