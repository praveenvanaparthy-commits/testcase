def parse_input(input_text):
    """
    Parses the input text (acceptance criteria or story) and returns structured data.
    """
    return [line.strip() for line in input_text.split('\n') if line.strip()]