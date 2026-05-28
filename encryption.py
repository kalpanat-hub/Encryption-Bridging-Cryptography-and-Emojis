emoji_dict = {
    'a': '😀', 'b': '😁', 'c': '😂', 'd': '🤣', 'e': '😃',
    'f': '😄', 'g': '😅', 'h': '😆', 'i': '😉', 'j': '😊',
    'k': '😋', 'l': '😎', 'm': '😍', 'n': '😘', 'o': '🥰',
    'p': '😗', 'q': '😙', 'r': '😚', 's': '🙂', 't': '🤗',
    'u': '🤔', 'v': '🤩', 'w': '🤨', 'x': '😐', 'y': '😑',
    'z': '😶', ' ': '🔸'
}

reverse_dict = {value: key for key, value in emoji_dict.items()}

def encrypt(message):
    result = ""
    for ch in message.lower():
        if ch in emoji_dict:
            result += emoji_dict[ch]
        else:
            result += ch
    return result

def decrypt(emoji_message):
    result = ""
    for symbol in emoji_message:
        if symbol in reverse_dict:
            result += reverse_dict[symbol]
        else:
            result += symbol
    return result

message = input("Enter message: ")

encrypted = encrypt(message)
print("Encrypted Message:", encrypted)

decrypted = decrypt(encrypted)
print("Decrypted Message:", decrypted)