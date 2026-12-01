#TODO: Complete the function

def getDistinctNumbers(numbers):
    # code here
    
    # fromkeys: each number becomes a key (duplicates collapse), value is None
    # dict keeps insertion order, so first-appearance order is preserved
    unique_keys = dict.fromkeys(numbers, None)

    # list(dict) returns the keys: [3, 1, 2, 1] -> [3, 1, 2]
    return list(unique_keys)

