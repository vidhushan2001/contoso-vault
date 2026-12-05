message: str = input("Message: ")

def count_letters(message: str)-> int:
    count: int = 0
    for counts in message:
        if "A" <= counts <= "Z" or "a" <= counts <="z":
            count+=1
    return count

print("Letters:",count_letters(message))