import hashlib

# text = "hello world"
# hash_object = hashlib.sha256(text.encode())
# hash_digest = hash_object.hexdigest()
# print(f"SHA Hash of {text} is {hash_digest} ")

def hash_file(file_path: str) -> str: # return SHA256 hash value
    """
    Computes the SHA-256 hash of the contents of the specified file.

    Parameters:
        file_path (str): The path to the file to be hashed.

    Returns:
        str: The hexadecimal SHA-256 hash digest of the file.
    """
    h = hashlib.new("sha256")
    with open(file_path, "rb") as file:
        while True:
            chunk = file.read(1024)
            if chunk == b"":
                break
            h.update(chunk)
        return h.hexdigest()


def verify_integraty(file1: str, file2: str) -> str:
    """
    Verify the both files (file1 and file2) are same by using hash_file(file_path) function

    Parameters:
        file1 (str): first file (file1_path)
        file2 (str): second file (file2_path)

    Returns:
        str: if both files are same : File is intact. No modification found
             if both files are different: File has been modified. Possibly unsafe
    
    """
    try:
        hash1 = hash_file(file1)
    except FileNotFoundError:
        return f"Error: file not found: {file1}"
    except Exception as e:
        return f"Error reading {file1}: {e}"

    try:
        hash2 = hash_file(file2)
    except FileNotFoundError:
        return f"Error: file not found: {file2}"
    except Exception as e:
        return f"Error reading {file2}: {e}"

    print(f"\nChecking integraty between {file1} and {file2}")
    if hash1 == hash2:
        return "File is intact. No modification found"
    else:
        return "File has been modified. Possibly unsafe"

if __name__ == "__main__":
    print(verify_integraty(r"my_virtual_env\sample files\original_file.jpeg", r"my_virtual_env\sample files\original_file - Copy.jpeg"))
    print(verify_integraty(r"my_virtual_env\sample files\original_file.jpeg", r"my_virtual_env\sample files\change_copy.jpeg"))