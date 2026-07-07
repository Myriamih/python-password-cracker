import hashlib
hash_result = hashlib.sha256("test".encode()).hexdigest()
print(f"Le hash à copier est : {hash_result}")