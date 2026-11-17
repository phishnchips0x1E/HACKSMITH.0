#================================#
#            VARIABLES           #
#================================#
ciphertext = input("ENTER TEXT TO DECRYPT:  ")
found_match = False
possible_results = []

#================================#
#             CAESAR             #
#================================#
all_results = []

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

commonword = ["the", 
              "and", 
              "sky", 
              "cyber", 
              "you", 
              "that", 
              "have",
              "flag", 
              "this"]

for number in range(0, 26):
    result = decrypt_caesar(ciphertext, number)
    all_results.append(result)
    for word in commonword:
        if word in result.lower():
            found_match = True
            if result not in possible_results:
                possible_results.append(("CAESAR:", result))
            break

#================================#
#             AT BASH            #
#================================#

def decrypt_atbash(ciphertext):
    text = ""
    for letter in ciphertext:
        if letter.islower():
            position = ord(letter) - ord('a')
            position = 25 - position
            text += chr(position + ord('a'))
        elif letter.isupper():
            position = ord(letter) - ord('A')
            position = 25 - position
            text += chr(position + ord('A'))  
        else:
            text += letter
    return(text)  

result = decrypt_atbash(ciphertext)
all_results.append(result)

for word in commonword:
    if word in result.lower():
        found_match = True
        if result not in possible_results:
            possible_results.append(("AT BASH", result))
        break


#================================#
#              AFFINE            #
#================================#
def decrypt_affine(ciphertext, a, b):
    text = ""
    a_inverse = pow(a, -1, 26)

    for letter in ciphertext:
        if letter.islower():
            position = ord(letter) - ord('a')
            position = position - b
            position = (position * a_inverse) % 26
            text += chr(position + ord('a'))
        elif letter.isupper():
            position = ord(letter) - ord('A')
            position = position - b
            position = (position * a_inverse) % 26
            text += chr(position + ord('A'))
        else:
            text += letter
    return(text)

valid_a = [1,
           3,
           5,
           7,
           9,
           11,
           15,
           17,
           19,
           21,
           23,
           25]

for a in valid_a:
    for b in range(0,26):
        result = decrypt_affine(ciphertext, a, b)
        all_results.append(result)

        for word in commonword:
            if word in result.lower():
                found_match = True
                if result not in possible_results:
                    possible_results.append(("AFFINE:", result))
                

if found_match:
    print("MATCHES FOUND!")
    for cipher_name, result in possible_results:
        print(cipher_name, result)
else:
    print("NO MATCHES FOUND")
    print("HERE ARE ALTERNATIVE OPTIONS: ")
    for result in all_results[:5]:
        print(result)
    
    unique_results = []
    
    for result in all_results:
        if result not in unique_results:
            unique_results.append(result)
    for result in unique_results[:5]:
        print(result)