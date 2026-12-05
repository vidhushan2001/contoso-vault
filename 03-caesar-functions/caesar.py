message: str = input("Enter the message:")
key: int = int(input ("Enter the key:"))
alphabet: int = 26

def shiftChar(character: str,key: int)->str:                    #passing the values in perameter as a single character and key
    if "A" <= character <= "Z" or "a" <= character <="z":       # check the character is wheater upper or lower cases a - z
            firstLetter: str = "A"                              #at first define the starting  value as capital
            lastLetter: str="Z"                                 #at first define the ending ascii value as capital
            if "a"<= character:                                 # check if the character is lower case
                firstLetter = "a"                               # then define again starting value as lower case
                lastLetter="z"                                  #then define again endiging value as lower case
            shifted: int = ord(character)+key
            if shifted > ord(lastLetter):
                shifted-=alphabet                               # shift the letter value according to encryption or decryption using key
                                                            
            elif shifted < ord(firstLetter):
                shifted+=alphabet
            return chr(shifted)
    else:
        shifted=ord(character)      # Return the character after processing
        
    return chr(shifted)             # Return the character without shifting non-alphabet
    
def encryption(message,key):
    cipherText: str = ""                #in this block encrypt the massage using function called shiftChar()
    for character in message:
        cipherText+=shiftChar(character,key)
    return cipherText

def decryption(cipherText: str, key: int)-> str:
     plainText: str = encryption(cipherText,-key)   #In this block, de crypt the ciphertext using same encryption function
     return plainText

cipherText: str = encryption(message,key)
plainText: str = decryption(cipherText,key)
assert message==plainText
print(f"Ciphertext: {cipherText}")
print(f"Plaintext: {plainText}")

