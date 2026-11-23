
message:str = input("Message: ")        #Get the input massage from user.
key:int = int(input("Key: "))           #Take input the key that want to encrypt how many latters forwarded
alphabetTotalLetters:int = 26           #Initalized integer value in this variable
cipherText:str = ""                     #Declared a empty string variable to concodinate each encrypted character
plainText:str =""                       #Declared a empty string variable to concodinate each decrypted character

#this for loop code block for encrypt the massage

for character in message:                      #used for loop to iterate the character which is stored in "message" variable
    if 'A' <= character <='Z':                 #Using if condition, we filter the character(letters) between A-Z (including A and Z)
        shifted:int = ord(character)+key       #creating integer variable called"shifted" to store the ASCII value with added key
        if shifted > ord('Z'):                 #used if condition for wrap the text around A-Z
            shifted-=alphabetTotalLetters
        cipherText+=chr(shifted)    

    elif 'a' <= character <='z':               #Using elif condition, filter the character(letters) between a-z (including a and z)
        shifted:int = ord(character)+key       #creating integer variable called"shifted" to store the ASCII value with added key
        if shifted > ord('z'):                 #used if condition for wrap the text around a-z
            shifted-=alphabetTotalLetters
        cipherText+=chr(shifted) 
    else:
        cipherText+=character     #concodinate the characters other than upper and lower case alphabet


#this for loop code block for decrypt the massage

for character in cipherText:                   #used for loop to iterate the character which is stored in "cipherText" variable
    if 'A' <= character <='Z':                 #Using if condition, we filter the character(letters) between A-Z (including A and Z)
        shifted:int = ord(character)-key       #creating integer variable called"shifted" to store the ASCII value with substracted key
        if shifted < ord('A'):                 #used if condition for wrap the text around A-Z
            shifted+=alphabetTotalLetters
        plainText+=chr(shifted)    

    elif 'a' <= character <='z':               #Using elif condition, filter the character(letters) between a-z (including a and z)
        shifted:int = ord(character)-key       #creating integer variable called "shifted" to store the ASCII value with substracted key
        if shifted < ord('a'):                 #used if condition for wrap the text around a-z
            shifted+=alphabetTotalLetters
        plainText+=chr(shifted) 
    else:
        plainText+=character     #concodinate the characters other than upper and lower case alphabet

assert message==plainText        #verify the decryption is valid
print(f"Ciphertext: {cipherText}\nPlaintext: {plainText}")      #using placeholder and newline, printed the ciphertext and plainText