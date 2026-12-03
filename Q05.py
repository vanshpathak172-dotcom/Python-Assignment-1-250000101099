# Write a program to demonstrate the use of valid and invalid Python identifiers.
valid_name = "student"
_valid = "value"
name1 = "Python"

identifiers = ["student", "_valid", "name1", "1name", "my-name", "class"]
for item in identifiers:
    print(item, "is valid:", item.isidentifier())
