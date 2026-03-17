import hashlib

def get_file_hash(file_bytes):

    hasher = hashlib.sha256()
    hasher.update(file_bytes)
    return hasher.hexdigest()
