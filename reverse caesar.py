def reverse_caesar (text,shift):
    key=("abcdefghijklmnopqrstuvwxyz")
    decrypted_text=""
    for char in text.lower():
        index=key.find(char)
        new_index=(index-shift)%len(key)
        decrypted_text+=key[new_index]
    return decrypted_text
user_text=input("enter text")
user_shift=int(input("enter shift"))
result=reverse_caesar(user_text,user_shift)    
print (result)

       
    