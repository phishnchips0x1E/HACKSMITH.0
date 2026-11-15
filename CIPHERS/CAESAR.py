#================================#
#            VARIABLES           #
#================================#
ciphertext = input("ENTER TEXT TO DECRYPT:  ")
found_match = False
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

commonword = ["the", "and", "sky", "cyber", "you", "that", "have", "this"]

for number in range(0, 26):
    result = decrypt_caesar(ciphertext, number)
    for word in commonword:
        if word in result.lower():
            if found_match == False:
                print("FOUND:" + result)
                break


    


