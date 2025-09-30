# String Calculator with Custom Delimiters
def add(numbers: str) -> int:
    if numbers == "":
        return 0

    # default delimiter
    delimiter = ","

    # TODO: Check for custom delimiter
    if numbers.startswith("//"):
        delimiter_section, numbers = numbers[2:].split("\n", 1)

        # TODO: handle custom delimiter with trailing length
        if delimiter_section.startswith("[") and delimiter_section.endswith("]"):
            delimiter = delimiter_section[1:-1]
        else:
            delimiter = delimiter_section

    # TODO: Replace newlines with delimiter if delimiter is not newline
    if delimiter != "\n":
        numbers = numbers.replace("\n", delimiter)

    nums_parts = numbers.split(delimiter)
    nums = [int(n) for n in nums_parts]

    negatives = [n for n in nums if n < 0]
    if negatives:
        raise ValueError(f"negative numbers not allowed: {','.join(map(str, negatives))}")

    # Ignore numbers > 1000
    nums = [n for n in nums if n <= 1000]

    return sum(nums)

