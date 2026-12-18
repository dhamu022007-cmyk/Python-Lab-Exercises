# 1. Implement a Python program to sort a dictionary by keys in both ascending and
# descending order.

d={'b':2,'a':1,'c':3}
asc=dict(sorted(d.items()))
print("Ascending order",asc)
desc=dict(sorted(d.items(),reverse=True))
print("Descending order",desc)
