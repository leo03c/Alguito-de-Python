import random

contra = ""
caracteres = "1234567890!@#$%^&*()_+"

for i in range(16):
    contra += random.choice(caracteres)

print(contra)
