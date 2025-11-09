"""
Date: Nov 9 2025
"""


from module.hash import hash_file, verify_integraty
from module.encrpytion import aes_encrypt_decrypt, rsa_encrypt_decrypt
from module.password import verify_password, check_password_strength, hash_password
import time
import itertools
import sys

#To create menu animation
def animate_loading(duration_seconds: int):
    spinner = itertools.cycle(['S', 'SE', 'SEC','SECU','SECUR','SECURE'])
    start_time = time.time()
    while time.time() - start_time < duration_seconds:
        sys.stdout.write(f'\rLoading {next(spinner)} ')
        sys.stdout.flush()
        time.sleep(0.18) # Controls the speed of the animation
    clear_length = len('Loading ') + max(len(s) for s in ['S', 'SE', 'SEC','SECU','SECUR','SECURE'])
    sys.stdout.write('\rDone!' +' ' * (clear_length - len('Done!')) + '\n') # Clear the line and add "Done!"


print(""" 
Weclome to Cyber Security software command line v1.0
Ready to explore Cyber Security tools
Tools loading...
""")

animate_loading(1)


while True:
    time.sleep(2)
    print("""
1. Generate SHA256 hash of a file
2. Verify Integraty of a file
3. Symmetric encryption/decryption (same key)
4. Aysemmetric encryption/decryption (public, private key)
5. Verify your passwords
6. Exit
""")
    choice = int(input("Choose what you want to do: "))
    match choice:
        case 1:
            file_name = input("Enter the name of your file: ")
            file_path = input("Enter the path of a file you want to hash: ")
            SHA256_hash = hash_file(file_path)
            animate_loading(1)
            print(f"SHA256 hash of the file {file_name} is {SHA256_hash}")
        
        case 2:
            print("Check if the file is same before and after transmission like sending or downloading etc")
            file1 = input("Provide file path before transmission: ")
            file2 = input("Provide file path after transmission: ")
            result = verify_integraty(file1, file2)
            animate_loading(1)
            print(result)
        
        case 3:
            message = input("Enter a message to encrypt: ")
            key, cipther_text, plain_text = aes_encrypt_decrypt(message)
            animate_loading(1)
            print("Cipher message is:")
            print(cipther_text)
        
        case 4:
            message = input("Enter a message to encrypt: ")
            cipther_text, plain_text = rsa_encrypt_decrypt(message)
            animate_loading(1)
            print("Cipher message is:")
            print(cipther_text)

        case 5:
            while True:
                password = str(input("Enter a strong password: "))
                result = check_password_strength(password)
                animate_loading(1)
                print(result)
                if result.startswith("Weak"):
                    print("Please make your password strong by applying the suggestion you got: ")
                else:
                    break
            print("Since your password is strong, generating hash for your password")
            animate_loading(1)
            hashed_password = hash_password(password)
            print(f"Password hash: {hashed_password}")
            password2 = input("\nRe-Enter your password for verification: ")
            print(verify_password(password2, hashed_password))
        
        case 6:
            print("exiting...")
            time.sleep(1)
            print("Please be safe and secure")
            break




