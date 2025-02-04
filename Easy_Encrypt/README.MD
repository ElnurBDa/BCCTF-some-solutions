Task:
RE is fun but these binary things are so weird!


- To dump - `objdump -M intel -d  easy > dump` 
- Then:

In the main function, we can see a hardcoded value being loaded into memory:
```bash
48 b8 73 70 70 63 77  movabs rax,0x7f04487763707073
48 ba 05 04 6c 40 05  movabs rdx,0x435d4005406c0405
48 89 85 a0 fe ff ff  mov    QWORD PTR [rbp-0x160],rax
48 89 95 a8 fe ff ff  mov    QWORD PTR [rbp-0x158],rdx
48 b8 6e 40 03 68 79  movabs rax,0x734107796803406e
48 89 85 b0 fe ff ff  mov    QWORD PTR [rbp-0x150],rax
c6 85 b8 fe ff ff 4c  mov    BYTE PTR [rbp-0x148],0x4c
```
This is likely the encrypted flag or a part of it.

The XOR operation is performed using a key, which is likely derived from the user input. From the code, we can see that the key is 0x37333331 (which corresponds to the string "1337" in ASCII).

When you run the script, it should output the decrypted flag.


Answer: 'BCCTF{7H47_w4snt_s0_H4rD}'

