letter = input("Please write some text. ")

ENCODED_ATBASH = "xlnkhxr"

def atbash(letter):
     result = ""
     for char in letter:
            result +=chr(ord("z") - (ord(char) - ord("a")))

     return result       

print("Decoded:", letter)