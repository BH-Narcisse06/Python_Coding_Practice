def caesar(text, shift, encrypt=True):
    if not isinstance(text, str):
        return "Text has to be a string"
    if text == "":
        return "Text must not be an empty string"
    if type(shift) != int or not 1 <= shift <= 25:
        return "Shift must be an integer between 1 and 25"
    if encrypt == False:
        shift = -shift
    letters = "abcdefghijklmnopqrstuvwxyz"
    shifted_letters = letters[shift:] + letters[:shift]
    dictionary = str.maketrans(letters + letters.upper(), shifted_letters + shifted_letters.upper())
    return text.translate(dictionary)

def encryption(text, shift):
    return caesar(text, shift)

def decryption(text, shift):
    return caesar(text, shift, False)

peform = input("Enter the number of what you want to peform. 1. Encryption or 2. Decryption: ")

if peform == "":
    print("You did not select anything. Please try again later.")

elif peform == "1." or peform == "1":
    text = input("Enter what you want to encrypt: ")
    shift = int(input("Enter an integer x, where 1 <= x <= 25: "))
    encrypted_text = encryption(text, shift)
    print(f"--> {encrypted_text}")
    print("Thank you for using our encryption services 😊😎")

elif peform == "2." or peform == "2":
    text = input("Enter what you want to decrypt: ")
    shift = int(input("Enter an integer x, where 1 <= x <= 25: "))
    decrypted_text = decryption(text, shift)
    print(f"--> {decrypted_text}")
    print("Thank you for using our decryption services 😊😎")
else:
    print("You did not enter a valid option")
