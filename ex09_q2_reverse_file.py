# (No problem statement in the source file)
# Ex 9 - Q2: File handling - write reversed contents to a new file

file1 = open("source.txt", "r")
text = file1.read()
file1.close()
reversed_text = text[::-1]
file2 = open("reversed.txt", "w")
file2.write(reversed_text)
file2.close()
print("File successfully reversed!")
f=open("reversed.txt",'r')
l=f.readlines()
print(l)
