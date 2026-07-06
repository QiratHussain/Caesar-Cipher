alphabets=['a','b','c','d','e','f','g','h','i','j','k','l','m','n','o','p','q','r','s','t','u','v','w','x','y','z']

logo='''
,adPPYba, ,adPPYYba,  ,adPPYba, ,adPPYba, ,adPPYYba, 8b,dPPYba,  
a8"     "" ""     `Y8 a8P_____88 I8[    "" ""     `Y8 88P'   "Y8  
8b         ,adPPPPP88 8PP"""""""  `"Y8ba,  ,adPPPPP88 88          
"8a,   ,aa 88,    ,88 "8b,   ,aa aa    ]8I 88,    ,88 88          
 `"Ybbd8"' `"8bbdP"Y8  `"Ybbd8"' `"YbbdP"' `"8bbdP"Y8 88          
                                                                  

           88             88                                 
           ""             88                                 
                          88                                 
 ,adPPYba, 88 8b,dPPYba,  88,dPPYba,   ,adPPYba, 8b,dPPYba,  
a8"     "" 88 88P'    "8a 88P'    "8a a8P_____88 88P'   "Y8  
8b         88 88       d8 88       88 8PP""""""" 88          
"8a,   ,aa 88 88b,   ,a8" 88       88 "8b,   ,aa 88          
 `"Ybbd8"' 88 88`YbbdP"'  88       88  `"Ybbd8"' 88          
              88                                             
              88                                             
'''
#============================================================
def cipher(message, shift,direction):
    output=""
    for letter in message:
        if letter not in alphabets:
            output+=letter
        else:  
            if 'encode' in direction:
                shifted= alphabets.index(letter)+int(shift)
            elif 'decode'in direction:
                shifted= alphabets.index(letter)-int(shift)
            else :
                shifted= alphabets.index(letter)
            shifted %= len(alphabets)
            output+=alphabets[shifted]
    print(f"Message= {output}")




#===========================================================
print(logo)
while True:
    direction=input("Do you want to encode or decode a message?\n").lower()
    message=input("Type your message: \n").lower()
    shift= input("How many shifts do you want? \n")
    cipher(message,shift,direction)
    restart=input("Do you want to continue or not?\n").lower()
    if 'yes' not in restart:
        print("Good bye")
        break;