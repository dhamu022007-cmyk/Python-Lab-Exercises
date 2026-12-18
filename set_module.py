# 07. Implement the basic operations of set using module.
#  Create two python file set_module.py and mainpgm.py
#  In set_module.py file create necessary functions for set operations
#  In mainpgm.py file import first file and execute.

def set_union(s1,s2):
    return sorted(s1|s2)
def set_intersection(s1,s2):
    return sorted(s1&s2)
def set_difference(s1,s2):
    return sorted(s1-s2)
def set_symmetric_difference(s1,s2):
    return sorted(s1^s2)
