# boxPrint.py

**Function Description:**

The `box_print` function is designed to print a box using a specified symbol. The box can have a varying width and height, and the symbol used to draw the box must be a single character string.

**Function Parameters:**

- `symbol`: The symbol used to draw the box.
- `width`: The width of the box.
- `height`: The height of the box.

**Function Behavior:**

1.  The function checks if the `symbol` is a single character string. If not, it raises an `Exception` with an error message.
2.  The function checks if the `width` and `height` are greater than 2. If not, it raises an `Exception` with an error message.
3.  It prints the top border of the box by repeating the `symbol` for the specified `width`.
4.  It prints the middle borders of the box by repeating a line with the `symbol` at the