from collections import defaultdict

# TODO: Complete the given function
def group_anagrams(strs):
    if not strs:
        return []
    anagrams = defaultdict(list)
    # Complete the code
    for s in strs:
        # Sort each string to create a key - anagrams will have the same sorted string
        sorted_s = ''.join(sorted(s))
        # Add the original string to the list for this key
        anagrams[sorted_s].append(s)

    # Return the values (lists of anagrams)
    return list(anagrams.values())

# Example usage
input_strings = ["eat", "tea", "tan", "ate", "nat", "bat"]
print(group_anagrams(input_strings))