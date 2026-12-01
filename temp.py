import hashlib

correct_pw_hash = open('level5.hash.bin', 'rb').read()

#print(correct_pw_hash)


def hash_pw(pw_str):
    pw_bytes = bytearray()
    pw_bytes.extend(pw_str.encode())
    m = hashlib.md5()
    m.update(pw_bytes)
    return m.digest()

with open('dictionary.txt', 'r') as f:
    for line in f:
        word= line.strip()
        if hash_pw(word) == correct_pw_hash:
            print("Password is: ", word)
            break
