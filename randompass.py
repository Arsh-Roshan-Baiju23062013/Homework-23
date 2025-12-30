import random
import string

def generate_random_string(length):
    characters = string.ascii_letters + string.digits
    result = ''.join(random.choices(characters, k=length))
    return result
print("Password=")
print(generate_random_string(10))