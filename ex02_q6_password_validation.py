# 6. Implement the Password validation program to check if a password is valid or not
# based on the password policies mention below:
# Password should not contain any space.
# Password should contain at least one digit (0-9).
# Password length should be between 8 to 15 characters.
# Password should contain at least one lowercase letter(a-z).
# Password should contain at least one uppercase letter(A-Z).
# Password should contain at least one special character (@, #, %, &, !, $, etc…)

print("NOTE: \n Password should not contain any space \n Password should contain at least one digit (0-9)\nPassword length should be between 8 to 15 characters.\n Password should contain at least one lowercase letter(a-z).\n Password should contain at least one uppercase letter(A-Z) \nPassword should contain at least one special character \n")
p=input("Enter password:")
has_digit=False
has_lower=False
has_upper=False
has_special=False
special_chars='@#$%^&*!'
if p.isspace():
    print("Invalid password: SHOULD NOT CONTAIN SPACES")
elif len(p)<8:
    print("Invalid Password: between 8 and 15 characters")
else:
    for ch in p:
        if ch in special_chars:
            has_special=True
        elif ch >= 'a' and ch <= 'z':
            has_lower=True
        elif ch >= 'A' and ch <= 'Z':
            has_upper=True
        elif ch >= '0' and ch <= '9':
            has_digit=True
if has_digit and has_lower and has_upper and has_special:
    print("Password is valid")
else:
    print("Password is not valid: Does not meet all conditions")
