# output: "print"
# input: "input" (default: string)

message: str = input("Message: ")
key: int = int(input("Key: "))

# print(type(message))
# print(type(key))

# 'str' -> STRING (words)
# 'int' -> INTEGER (whole numbers)

ciphertext = ""

for letter in message:
    ciphertext_letter = chr(ord(letter) + key)
    ciphertext += ciphertext_letter

print(ciphertext)

# message = "UPDATE"

# "U" -> "X"
# "P" -> "S"
# "D" -> "G"
# "A" -> "D"
# "T" -> "W"
# "E" -> "H"

# "" -> "" + "X" -> "X"
# "X" -> "X" + "S" -> "XS"
# "XSG"
# "XSGD"
