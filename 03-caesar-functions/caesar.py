ALPHABET_SIZE:int = 26

#Shift a single character forward or backward using the given key
def shift_char(character:str ,key:int)->str:

    #If the character is not a letter, return it unchanged
    if not character.isalpha():
            return character
    
    #Find the starting ASCII position based on uppercase or lowercase
    if character.isupper():
         start_position:int=ord("A")
    elif character.islower():
         start_position=ord("a")

    #Get the position of the character within the alphabet
    position:int = ord(character)-start_position

    #Shift the character and use modulo to wrap around the alphabet
    shifted_position:int = (position+key) % ALPHABET_SIZE

    #Convert the new position back into a character
    shifted_character:str = chr (shifted_position + start_position)
    return shifted_character

#Encrypt the complete message by shifting each character
def encrypt(message: str, key: int) -> str:

    #Start with an empty ciphertext
    ciphertext:str = ""

    #Go through each character in the message
    for character in message:
        ciphertext += shift_char(character, key)
    #Return the concadinated text
    return ciphertext

#Decrypt the ciphertext using the opposite key
def decrypt(ciphertext:str , key:int) -> str:
    return encrypt(ciphertext, -key)

#Ask the user to enter a message and encryption key
message:str = input("Message: ")
key:int = int(input("Key: "))

#Encrypt the original message and display the ciphertext
ciphertext:str = encrypt(message, key)
print(f"Ciphertext: {ciphertext}")

#Decrypt the ciphertext and display the original message
plaintext:str = decrypt(ciphertext, key)
print(f"Plaintext: {plaintext}")

#Check whether the decrypted message matches the original message
assert plaintext == message
