#Get the message from the user
message: str = input("Message: ")

#Count the number of letters in the message
def count_letters(message: str) -> int:
    count: int = 0
    #Check each character in the message
    for counts in message:
        #Check whether the character is a letter
        if counts.isalpha():
            count += 1
    #Return the total number of letters
    return count

#Display the total number of letters
print("Letters:", count_letters(message))
