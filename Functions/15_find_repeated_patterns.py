def find_repeated_patterns(numbers: list[float], k: int) -> list[list[float]]:
    if k <= 0 or k > len(numbers):
        return []
    # Generate all contiguous patterns of length k
    pattern_tuples = [tuple(numbers[i:i + k]) for i in range(len(numbers) - k + 1)]
    counts: dict[tuple[float, ...], int] = {}
    for pattern in pattern_tuples:
        counts[pattern] = counts.get(pattern, 0) + 1
    # Return each repeated pattern once, preserving order within the pattern
    return [list(pattern) for pattern, count in counts.items() if count > 1]


print(find_repeated_patterns([1, 2, 3, 1, 2, 3, 4], 3))
print(find_repeated_patterns([1.5, 2.5, 1.5, 2.5, 3.5], 2))
print(find_repeated_patterns([1, 2, 1, 2, 1, 2], 2))
print(find_repeated_patterns([1, 2, 3, 4], 2))
