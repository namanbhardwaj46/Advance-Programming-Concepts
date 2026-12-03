# Invalid Book Name Exception (Assignment)
## Problem Statement
Implement a class `BookNameValidator` that validates a book name. The validation requires that the book name must start
with the string "`Scaler Java`". If the book name doesn't start with "`Scaler Java`", raise a custom exception 
`InvalidBookNameException` with the message "`Book name doesn't start with Scaler Java`". If the book name starts with 
"Scaler Java", print "`Book created!:<book_name>`".

## Instructions
- Implement the `validate` method inside the `BookNameValidator` class.
- The `validate` method should take a `book_name` as input.
- If the `book_name` doesn't start with "`Scaler Java`", raise an `InvalidBookNameException` with the message 
"`Book name doesn't start with Scaler Java`".
- If the `book_name` starts with "`Scaler Java`", print "Book created!:<book_name>"
- The `InvalidBookNameException` class is already implemented for you.