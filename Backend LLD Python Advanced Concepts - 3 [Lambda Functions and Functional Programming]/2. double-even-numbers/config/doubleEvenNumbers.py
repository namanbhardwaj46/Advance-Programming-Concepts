def is_even(num):
    return num % 2 == 0


def double(num):
    return num * 2

# TODO: Implement the function below
def filter_and_double_even_numbers(numbers):
    # code here
    # Correct implementation
    return list(map(double, filter(is_even, numbers)))
