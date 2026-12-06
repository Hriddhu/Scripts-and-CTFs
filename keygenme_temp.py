import hashlib
from cryptography.fernet import Fernet
import base64


digest=(hashlib.sha256(b"JOHNSON")).hexdigest()
#print(digest)
target = [4,5,3,6,2,7,1,8]
for i in target:
    print(digest[i])
