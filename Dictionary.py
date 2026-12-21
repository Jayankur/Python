# Q.Why does this happen?

d = {1: "One", 1: "ONE", 2: "Two"} # here key 1 is used 2 times, so the last value will be stored in the dictionary.
print(d)