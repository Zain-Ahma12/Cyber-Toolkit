import secrets
from cryptography.hazmat.primitives.ciphers.aead import AESGCM
from cryptography.hazmat.primitives.asymmetric import rsa, padding
from cryptography.hazmat.primitives import hashes


#symetric encryption

def aes_encrypt_decrypt(message: str)-> tuple[str, str, str]:

    """Encrypt and decrypt a message using AES-GCM with a freshly generated key.

        This function generates a random 256-bit key and a 96-bit (12 byte) nonce,
        encrypts the supplied string (encoded as UTF-8) using AES-GCM, then immediately
        decrypts it and returns the key and ciphertext in hexadecimal form along
        with the decrypted plaintext string. The ciphertext returned is the raw
        nonce concatenated with the AES-GCM ciphertext (so the first 12 bytes are
        the nonce).

        Return value:
                (key_hex, ciphertext_hex, plaintext_str)

        Notes:
                - The function uses fresh randomness on each call; `key_hex` and
                    `ciphertext_hex` will be different each time for the same input.
                - The returned `plaintext_str` is provided as a verification that
                    decrypting the generated ciphertext with the generated key recovers
                    the original `message`.

        Examples
        --------
        >>> key_hex, ciphertext_hex, plaintext = aes_encrypt_descrypt(""Hi, Welcome back")
        >>> key_hex #different for each execution
        32bfdedd12d4dead212bee8df8faf57a0fcb445a7db0b36b2b512d79575d72d4
        >>> ciphertext_hex #different for each execution
        b296cda05e1dc63e534d3c3608ea3e58ae9e74a209b48e479e3cf2759a822dc9abc1b264cd59532ccdd1c0d5
        >>> plaintext
        Hi, Welcome back

        """
    key = secrets.token_bytes(32)
    nonce = secrets.token_bytes(12)
    aes = AESGCM(key)

    # AESGCM.encrypt returns ciphertext + 16-byte authentication tag
    encrypted = aes.encrypt(nonce, message.encode(), None)
    ciphertext = nonce + encrypted  # nonce (12 bytes) + ciphertext + tag (16 bytes)

    # For decryption, split nonce and encrypted data
    plaintext = aes.decrypt(ciphertext[:12], ciphertext[12:], None)

    return key.hex(), ciphertext.hex(), plaintext.decode()


#asymetric enryption
def rsa_encrypt_decrypt(message: str)-> tuple[str, str]:
    """
    Encrypt and decrypt a message using RSA with OAEP padding.

    This function generates a new 2048-bit RSA key pair, encrypts the message
    with the public key, then decrypts it with the private key to demonstrate
    the round-trip encryption/decryption process.

    Args:
        message (str): The plaintext message to encrypt

    Returns:
        tuple[str, str]: A tuple containing:
            - ciphertext_hex (str): Encrypted message as a hexadecimal string
            - plaintext (str): Decrypted message, should match input

    >>> ciphertext_hex, plaintext = rsa_encrypt_decrypt("Hello Python")
    >>> ciphertext_hex #different for each execution
    dc4788543fc8f0dac71eaed67a401b4ed6729e43c4644ff57771c7cd5f7eac14c19f53ffe49bbe1f2129e62ad02727072a18051bf97a5c90a00676a09117f055a2b52e04b4d36c7b2deb28e1415defa2901cb5886ddace6ec9c6a76752ca5acc4cd1fb1713c629e91f4d5cb1ef3ef85a4dc3b8c4115f8d288e5b5946e0be70f071ec65ccaad2bd328c610da2722bdae9c71d9f2cee8e1de4cf3590603f5e91b8731b5e03c30876a876014abcf31b0a8420b5f4121d15988f5cccee407a9c0d90de33bc7141fd14b7288579a96ec5512dfe92c6cddd663329dbe6540709c15e38e0fb954055f7dbe5f0680c870082a997ec4ea15d223d53edf613d4ad85a67270
    >>> plaintext
    Hello Python
    """
    private_key = rsa.generate_private_key(public_exponent=65537, key_size=2048)

    public_key = private_key.public_key()

    ciphertext = public_key.encrypt(
        message.encode(),
        padding.OAEP(
            mgf=padding.MGF1(algorithm=hashes.SHA256()),
            algorithm=hashes.SHA256(),
            label=None
        )
    )

    plaintext = private_key.decrypt(
        ciphertext,
        padding.OAEP(
            mgf=padding.MGF1(algorithm=hashes.SHA256()),
            algorithm=hashes.SHA256(),
            label=None
        )
    )

    return ciphertext.hex(), plaintext.decode()

if __name__ == "__main__":
    a,b,c = aes_encrypt_decrypt("Hi, Welcome back")
    # print(f"key: {a}")
    # print(f"ciphertext: {b}")
    # print(f"plaintext: {c}")

    ct, pt = rsa_encrypt_decrypt("Hello Python")
    print(f"Plaintext: {pt}")
    print(f"Ciphertext: {ct}")