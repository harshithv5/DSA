def prefix_sum(arr):
    prefix = [0] * len(arr)
    prefix[0] = arr[0]
    for i in range(1, len(arr)):
        prefix[i] = prefix[i-1] + arr[i]
    return prefix

# Example usage
arr = [2, 4, 6, 8]
prefix = prefix_sum(arr)
print("Prefix:", prefix)

# Query sum from index l to r
l, r = 1, 3
sub_sum = prefix[r] - (prefix[l-1] if l > 0 else 0)
print(f"Sum from {l} to {r}:", sub_sum)
