phone_number_digits={
    "0": "Zero",
    "1": "One",
    "2": "Two",
    "3": "Three",
    "4": "Four",
    "5": "Five",
    "6": "Six",
    "7": "Seven",
    "8": "Eight",
    "9": "Nine"
}
user_input=input("Enter Phone Number Digits (0-9): ")
output=""
for i in user_input:
    output+=phone_number_digits.get(i,"!")+" "
print(output)

