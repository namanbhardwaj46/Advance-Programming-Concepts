# TODO: Complete the given function
def processSentences(sentences):
    # Code here
    # Filter out sentences containing "python" (case-insensitive)
    filtered = list(filter(lambda sentence: "python" in sentence.lower(), sentences))

    # Map each filtered sentence to its length
    lengths = list(map(lambda x: len(x), filtered))

    # If no sentences remain after filtering, return 0
    if not lengths:
        return 0

    # Compute the average length
    avg_length = sum(lengths) / len(lengths)

    # Round down to the nearest integer and return
    return int(avg_length)

