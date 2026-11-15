#================================#
#            VARIABLES           #
#================================#
ciphertext = input("ENTER TEXT TO DECRYPT:  ")

#================================#
#            FUNCTIONS           #
#================================#

def decrypt_caesar(ciphertext, number):
    text = ""
     
    for letter in ciphertext:
        if letter.islower():
            position = ord(letter) - ord('a')
            position = position - number
            position = position % 26
            text += chr(position + ord('a'))
        elif letter.isupper():
            position = ord(letter) - ord('A')
            position = position - number
            position = position % 26
            text += chr(position + ord('A'))
        else:
            text += letter
    return(text)
    
for number in range(0, 26):
    decrypt_caesar(ciphertext, number)
    result = decrypt_caesar(ciphertext, number)
    print(result)


    


