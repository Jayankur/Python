# Q.Explain the reason for change / no change in id().

s = "Python"
print(id(s))
s = s + "3"
print(id(s))
# The reason for the change in id() is that strings in Python are immutable.
# There contents can't be modified directly.