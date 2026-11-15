#================================#
#            VARIABLES           #
#================================#
ciphertext = input("ENTER TEXT TO DECRYPT:  ")
shift = int(input("ENTER SHIFT VALUE (1-25): "))

#================================#
#            FUNCTIONS           #
#================================#

def decrypt_caesar(ciphertext, shift):
    text = ""
     
    for letter in ciphertext:
        if letter.islower():
            position = ord(letter) - ord('a')
            position = position - shift
            position = position % 26
            text += chr(position + ord('a'))
        elif letter.isupper():
            position = ord(letter) - ord('A')
            position = position - shift
            position = position % 26
            text += chr(position + ord('A'))
        else:
            text += letter
    return(text)
    
result = decrypt_caesar(ciphertext, shift)
print(result)


    


