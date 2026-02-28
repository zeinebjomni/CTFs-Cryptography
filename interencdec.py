import base64

data = "YidkM0JxZGtwQlRYdHFhR3g2YUhsZmF6TnFlVGwzWVROclh6ZzJhMnd6TW1zeWZRPT0nCg=="

# première couche Base64
decoded1 = base64.b64decode(data)

# nettoyer les b'' et \n
cleaned = decoded1.strip(b"\n").strip(b"'")

# deuxième couche Base64
decoded2 = base64.b64decode(cleaned)

# ⚠️ Afficher en hex pour éviter UnicodeDecodeError
print("En base64 :", decoded1)

# ⚠️ Afficher en bytes brute
print("En bytes :", decoded2)
# afficher en ASCII pour chaque byte si c'est imprimable
print("ASCII lisible :", ''.join([chr(b) if 32 <= b <= 126 else '.' for b in decoded2]))
data1=" b'd3BqdkpBTXtqaGx6aHlfazNqeTl3YTNrXzg2a2wzMmsyfQ==' "
decoded11=base64.b64decode(data1)
print("en base64**2 :", decoded11)

#the given string was double encoded to base64 then to ceasar cipher : double decryption from base64 + caesar cipher decryption gives the flag#