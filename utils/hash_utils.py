import hashlib

def file_hash(path, method="md5"):
    h = hashlib.new(method)
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(4096), b""):
            h.update(chunk)
    
    return h.hexdigest()

