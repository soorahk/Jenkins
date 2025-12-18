from Crypto.Cipher import AES
from Crypto import Random
from binascii import b2a_hex
import sys

def encrypt_decrypt(plaintext):
    # AES key length must be either 16, 24, or 32 bytes long
    key = b'samplekey1234567'  # 16-byte key for AES-128

    # Generate a random initialization vector (IV) with AES block size
    iv = Random.new().read(AES.block_size)

    # Create AES cipher object in CFB mode with the key and IV
    cipher = AES.new(key, AES.MODE_CFB, iv)

    # Encrypt the plaintext and prepend the IV to the ciphertext
    ciphertext = iv + cipher.encrypt(plaintext.encode())

    # Decrypt the ciphertext
    # Extract the IV from the beginning of the ciphertext
    iv_from_ciphertext = ciphertext[:AES.block_size]
    ciphertext_only = ciphertext[AES.block_size:]

    # Create a new AES cipher object for decryption
    decipher = AES.new(key, AES.MODE_CFB, iv_from_ciphertext)

    # Decrypt the ciphertext
    decrypted_text = decipher.decrypt(ciphertext_only)

    # Write the encrypted data to a file
    with open("output_encrypted.bin", "wb") as file_out:
        file_out.write(ciphertext)

    return key, iv, ciphertext_only, decrypted_text

if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Usage: python script.py <plaintext>")
        sys.exit(1)

    plaintext_input = sys.argv[1]
    key, iv, ciphertext, decrypted_text = encrypt_decrypt(plaintext_input)

    # Output results
    print("Encryption Key:", key)
    print("Initialization Vector (IV):", b2a_hex(iv))
    print("Encrypted Data (Ciphertext):", b2a_hex(ciphertext))
    print("Decrypted Data (Plaintext):", decrypted_text.decode())
