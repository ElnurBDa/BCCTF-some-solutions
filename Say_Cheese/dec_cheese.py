import base64

def decoder(encoded_str, key):
    # Base64 decode the encoded string
    decoded_str = base64.b64decode(encoded_str).decode()
    
    # Reverse the character-wise addition
    decoded_chars = []
    for i in range(len(decoded_str)):
        key_c = key[i % len(key)]
        decoded_c = chr((ord(decoded_str[i]) - ord(key_c)) % 256)
        decoded_chars.append(decoded_c)
    
    # Join the characters to form the original string
    return ''.join(decoded_chars)

def main():
    ciphertext = "wpbCi8KIwpfCh8OPwph5wqnCosK6woTCqcKnwq13wrfCh8KzwqnCpMKKccOJwrh8wqTCl3LDgcKHw4U="
    key = "THECAT"
    
    # Decoding the ciphertext to find the original input
    decoded_flag = decoder(ciphertext, key)
    print(f"Decoded flag: {decoded_flag}")

if __name__ == "__main__":
    main()
