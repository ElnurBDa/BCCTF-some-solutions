# Hardcoded encrypted flag
encrypted_flag = bytes.fromhex("73 70 70 63 77 48 04 7f 05 04 6c 40 05 40 5d 43 6e 40 03 68 79 07 41 73 4c")

# XOR key
key = bytes.fromhex("31 33 33 37")

# Decrypt the flag
flag = bytearray()
for i in range(len(encrypted_flag)):
    flag.append(encrypted_flag[i] ^ key[i % len(key)])

print(flag.decode())
