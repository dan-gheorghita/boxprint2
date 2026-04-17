```python
# Define a function to print a box using a specified symbol
def box_print(symbol, width, height):
    # Check if the symbol is a single character string
    if len(symbol) != 1:
        # Raise an exception if the symbol is not a single character string
        raise Exception('Symbol must be a single character string.')
    # Check if the width is greater than 2
    if width <= 2:
        # Raise an exception if the width is not greater than 2
        raise Exception('Width must be greater than 2.')
    # Check if the height is greater than 2
    if height <= 2:
        # Raise an exception if the height is not greater than 2
        raise Exception('Height must be greater than 2.')

    # Print the top border of the box
    print(symbol * width)
    # Print the middle borders of the box
    for i in range(height - 2):
        # Print a line with the symbol at the start and end, and spaces in between
        print(symbol + (' ' * (width - 2)) + symbol)
    # Print the bottom border of the box
    print(symbol * width)

# Try to print boxes with different parameters
try:
    # Print a box with a width of 4, a height of 4, and a symbol of '*'
    box_print('*', 4, 4)
    # Print a box with a width of 20, a height of 5, and a symbol of 'O'
    box_print('O', 20, 5)
    # Print a box with a width of 1, a height of 3, and a symbol of 'x'
    box_print('x', 1, 3)
    # Print a box with a width of 3, a height of 3, and a symbol of 'ZZ'
    box_print('ZZ', 3, 3)
except Exception as err:
    # Print an error message if an exception occurs
    print('An exception happened: ' + str(err))
# Try to print a box with invalid parameters
try:
    # Print a box with a width of 3, a height of 3, and a symbol of 'ZZ'
    box_print('ZZ', 3, 3)
except Exception as err:
    # Print an error message if an exception occurs
    print('An exception happened: ' + str(err))
```