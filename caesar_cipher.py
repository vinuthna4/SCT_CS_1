def encrypt(text, shift):
    result = ""

    for char in text:
        if char.isalpha():
            base = ord('A') if char.isupper() else ord('a')
            result += chr((ord(char) - base + shift) % 26 + base)
        else:
            result += char

    return result


def decrypt(text, shift):
    return encrypt(text, -shift)


print("Caesar Cipher Program")
print("1. Encrypt")
print("2. Decrypt")

choice = input("Enter your choice (1 or 2): ")
message = input("Enter your message: ")
shift = int(input("Enter shift value: "))

if choice == "1":
    encrypted_message = encrypt(message, shift)
    print("Encrypted Message:", encrypted_message)

elif choice == "2":
    decrypted_message = decrypt(message, shift)
    print("Decrypted Message:", decrypted_message)

else:
    print("Invalid choice")