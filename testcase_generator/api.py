from fastapi import FastAPI
from pydantic import BaseModel
from testcase_generator.parser import parse_input
from testcase_generator.generator import generate_test_cases

app = FastAPI()

class InputData(BaseModel):
    text: str

@app.post("/generate-test-cases")
def generate_cases(data: InputData):
    parsed = parse_input(data.text)
    test_cases = generate_test_cases(parsed)
    return {"test_cases": test_cases}
