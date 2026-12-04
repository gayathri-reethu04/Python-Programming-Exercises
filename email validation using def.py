import re
pattern=r"^[\w.+-]+@[\w-]+\.[a-zA-Z]{2,}$"
def is_valid_email(email):
    return bool(re.match(pattern,email))
print(is_valid_email("reethu04@gmail.com"))
print(is_valid_email("reethu#@@gamil$.c"))
print(is_valid_email("563tHHH-.@gmail.com"))
