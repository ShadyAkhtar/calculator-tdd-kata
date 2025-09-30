def add(numbers: str) -> int:
    if numbers == "":
        return 0

    # TODO: Check for custom delimiter
    if numbers.startswith("//"):
        delimiter, numbers = numbers[2:].split("\n", 1)
    else:
        delimiter = ","

    # TODO: Replace newlines with delimiter if delimiter is not newline
    if delimiter != "\n":
        numbers = numbers.replace("\n", delimiter)

    nums_parts = numbers.split(delimiter)
    return sum(int(n) for n in nums_parts)