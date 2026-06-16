def longest_common_prefix(strings):
    if not strings:
        return ""

    shortest = min(strings, key=len)
    print(shortest)
    for i, ch in enumerate(shortest):
        for s in strings:
            if s[i] != ch:
                return shortest[:i]

    return shortest


input_string = ["flow", "fleet", "flower", "flee"]
print(longest_common_prefix(input_string))