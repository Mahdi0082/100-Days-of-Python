
def encrypt():
    message= input("Enter your message: ")
    shift = int(input("How much do you want it to be shifted? "))
    alphabet = "abcdefghijklmnopqrstuvwxyz"
    encrypted_message = ""
    for i in message:
        if i.lower() in alphabet:
            position = alphabet.index(i.lower())
            shifted_letter = alphabet[(position + shift) % len(alphabet)]
            encrypted_message += shifted_letter.upper() if i.isupper() else shifted_letter
        else:
            encrypted_message += i

    print(encrypted_message)
    
def decrypt():
    decrypted_message = ""
    message= input("Enter your message: ")
    shift = int(input("How much do you want it to be shifted? "))
    alphabet = "abcdefghijklmnopqrstuvwxyz"
    for i in message:
        if i.lower() in alphabet:
            position = alphabet.index(i.lower())
            shifted_letter = alphabet[(position - shift) % len(alphabet)]
            decrypted_message += shifted_letter.upper() if i.isupper() else shifted_letter
        else:
            decrypted_message += i
    print(decrypted_message)
inp= input("Type 'Encode' to Encrypt, 'Decode' to Decrypt ").lower()
if inp == "encode":
    encrypt()
elif inp == 'decode':
    decrypt()
else:
    print("Error")
