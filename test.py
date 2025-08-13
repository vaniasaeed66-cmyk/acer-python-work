def caesar (text,shift):
    key = "abcdefghijklmnopqrstuvwxyz"
    encrypted_text=""
    for char in text.lower():
        if char == " ":
            encrypted_text+=char
        else:
            index = key.find(char)
            new_index = (index + shift) % len(key) 
            encrypted_text += key[new_index]
    return encrypted_text
usertext = input("enter yout text")
usershift = int(input("enter shift"))
result = caesar(usertext, usershift)
print("Final encrypted text:", result)

    