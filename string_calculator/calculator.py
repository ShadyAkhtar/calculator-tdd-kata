def add(numbers: str) -> int:
    if numbers == "":
        return 0
    numbers = numbers.replace("\n", ",")
    nums_parts = numbers.split(",")
    return sum(int(n) for n in nums_parts)