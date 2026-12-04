# Lab Report: Decrypting Files with Caesar Cipher and OpenSSL (AES-256)

## 1. Overview & Scenario
In this hands-on cybersecurity lab, data files in the user's home directory (`/home/analyst`) were encrypted. The objective was to navigate the Linux file system via the Bash shell, uncover hidden recovery instructions protected by a classical substitution cipher (Caesar cipher), and apply modern symmetric-key cryptography (`openssl` with AES-256-CBC) to decrypt and recover the protected file.

## 2. Tools & Cryptographic Concepts Used
- **Linux Bash Commands:** `ls`, `ls -a`, `cd`, `cat`
- **Text Translation (`tr`):** Character-set mapping to reverse a left-shift-3 Caesar cipher.
- **OpenSSL (`openssl aes-256-cbc`):** Command-line cryptography toolkit implementing symmetric Advanced Encryption Standard (256-bit key, Cipher Block Chaining mode) with PBKDF2 key derivation.

## 3. Step-by-Step Investigation & Execution

### Task 1: Directory Inspection & Initial Recon
Inspected the contents of `/home/analyst` and read `README.txt` to locate recovery instructions:

```bash
analyst@d443df47758d:~$ ls
Q1.encrypted  README.txt  caesar

analyst@d443df47758d:~$ cat README.txt
Hello,
All of your data has been encrypted. To recover your data, you will need to solve a cipher. To get started look for a hidden file in the caesar subdirectory.
```

### Task 2: Uncovering Hidden Files & Breaking the Caesar Cipher
Navigated into the `caesar` directory, revealed hidden dot-files using `ls -a`, inspected `.leftShift3`, and reversed the 3-character shift using `tr`:

```bash
analyst@d443df47758d:~$ cd caesar
analyst@d443df47758d:~/caesar$ ls -a
.  ..  .leftShift3

analyst@d443df47758d:~/caesar$ cat .leftShift3
Lq rughu wr uhfryhu brxu ilohv brx zloo qhhg wr hqwhu wkh iroorzlqj frppdqg:

rshqvvo dhv-256-fef -sengi2 -d -g -lq T1.hqfubswhg -rxw T1.uhfryhuhg -n hwwxeuxwh

analyst@d443df47758d:~/caesar$ cat .leftShift3 | tr "d-za-cD-ZA-C" "a-zA-Z"
In order to recover your files you will need to enter the following command:

openssl aes-256-cbc -pbkdf2 -a -d -in Q1.encrypted -out Q1.recovered -k ettubrute
```

### Task 3: Symmetric Decryption with AES-256-CBC
Returned to the home directory (`cd ~`) and executed the recovered OpenSSL command to decrypt `Q1.encrypted` into `Q1.recovered`:

```bash
analyst@d443df47758d:~/caesar$ cd ~
analyst@d443df47758d:~$ openssl aes-256-cbc -pbkdf2 -a -d -in Q1.encrypted -out Q1.recovered -k ettubrute

analyst@d443df47758d:~$ ls
Q1.encrypted  Q1.recovered  README.txt  caesar

analyst@d443df47758d:~$ cat Q1.recovered
If you are able to read this, then you have successfully decrypted the classic cipher text. You recovered the encryption key that was used to encrypt this file. Great work!
```

**Command Breakdown:**

| Flag / Argument | Function |
| :--- | :--- |
| `aes-256-cbc` | Specifies the symmetric encryption cipher (AES 256-bit in CBC mode). |
| `-pbkdf2` | Applies Password-Based Key Derivation Function 2 to strengthen key security. |
| `-a` | Specifies Base64 encoding/decoding for the encrypted text. |
| `-d` | Instructs OpenSSL to perform decryption. |
| `-in Q1.encrypted` | Defines the input encrypted file. |
| `-out Q1.recovered` | Defines the output plaintext recovery file. |
| `-k ettubrute` | Supplies the symmetric decryption passphrase. |

## 4. Key Takeaways & Security Relevance
- **Classical vs. Modern Cryptography:** Classical substitution ciphers like Caesar offer no real security against modern analysis (`tr` reverses them instantaneously), whereas AES-256 paired with PBKDF2 provides strong confidentiality for Data at Rest.
- **Key Protection:** The strength of symmetric encryption depends entirely on keeping the shared secret key (`-k`) confidential; storing decryption keys in plaintext or weak ciphers compromises the entire encrypted asset.
