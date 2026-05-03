print("🔐 Caesar Cipher Encryption Tool")

def encrypt(text, shift):
    result = ""

    for char in text:
        if char.isalpha():
            shift_base = 65 if char.isupper() else 97
            result += chr((ord(char) - shift_base + shift) % 26 + shift_base)
        else:
            result += char

    return result


def decrypt(text, shift):
    return encrypt(text, -shift)


choice = input("Type 'E' to Encrypt or 'D' to Decrypt: ").lower()

message = input("Enter your message: ")
shift = int(input("Enter shift number (e.g. 3): "))

if choice == "e":
    print("\nEncrypted Message:")
    print(encrypt(message, shift))

elif choice == "d":
    print("\nDecrypted Message:")
    print(decrypt(message, shift))

else:
    print("Invalid choice")
