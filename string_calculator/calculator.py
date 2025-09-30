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
    nums = [int(n) for n in nums_parts]

    negatives = [n for n in nums if n < 0]
    if negatives:
        raise ValueError(f"negative numbers not allowed: {','.join(map(str, negatives))}")

    # Ignore numbers > 1000
    nums = [n for n in nums if n <= 1000]

    return sum(nums)
    
