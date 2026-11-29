def encrypt(text, key):
    result = ""
    for char in text.upper():
        if char.isalpha():
            x = ord(char) - 65
            y = (x * key) % 26
            result += chr(y + 65)
        else:
            result += char
    return result

text = "HELLO WORLD"
key = 7
print("Encrypted:", encrypt(text, key))

def decrypt(text):
    result = ""
    inverse_key = 15  
    
    for char in text.upper():
        if char.isalpha():
            x = ord(char) - 65
            y = (x * inverse_key) % 26
            result += chr(y + 65)
        else:
            result += char
    return result

print("Decrypted:", decrypt("XUBBEW OAPBX"))
