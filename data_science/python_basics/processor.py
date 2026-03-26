def read_numbers(file_path):
    with open(file_path) as f:
        for line in f:
            yield line.strip()