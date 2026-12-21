# Q.Explain how numbers are converted internally.

b = bytes([65, 66, 67])
print(b)
# In Python, the bytes() function converts numbers into their corresponding ASCII character values (for numbers from 0 to 127).
# bytes() takes a list of integers.
# Each integer is converted into an 8-bit binary value (one byte).
# Python stores these values as bytes.