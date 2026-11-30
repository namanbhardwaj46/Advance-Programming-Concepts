# TODO: Implement the function below to count the frequency of each integer
def count_frequency(arr):
    dict = {}
    for i in arr:
        if i not in dict:
            dict[i] = 1
        else:
            dict[i] += 1
    return dict

# Example usage:
arr = [1, 2, 3, 4, 1, 2, 3, 1, 2, 1]
frequency = count_frequency(arr)
print(frequency) # Output: {1: 4, 2: 3, 3: 2, 4: 1}