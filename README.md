# 🔑 Simple XOR Encryption Tool

This project demonstrates a **basic symmetric encryption algorithm** using XOR (exclusive OR).  
It’s a great way for students to learn the **core idea of encryption** without diving into heavy math.

---

## 🚀 Features
- Encrypts any text message with a secret key.
- Decrypts the ciphertext back to the original message using the same key.
- Simple code, easy to understand for beginners.
- Demonstrates the principle of **symmetric encryption**.

---

## 📂 Project Structure
```

xor_cipher/
│── xor_cipher.py   # Main program
│── README.md       # Project documentation

````

---

## ▶️ Usage
Run the program:

```bash
python3 xor_cipher.py
````

Example:

```
=== Simple XOR Encryption Tool ===
Enter your message: HELLO
Enter your secret key: KEY

Encrypted text (may look strange!):
*

Decrypted text (original message):
HELLO
```

---

## 🧠 How XOR Encryption Works

### 1. XOR Basics

XOR (exclusive OR) compares two bits:

* `0 ^ 0 = 0`
* `1 ^ 1 = 0`
* `0 ^ 1 = 1`
* `1 ^ 0 = 1`

Rule: **XOR is 1 if the inputs are different, 0 if they’re the same.**

---

### 2. Magic Property

```
(A ^ B) ^ B = A
```

* Encrypt: `message ^ key = ciphertext`
* Decrypt: `ciphertext ^ key = message`

The **same operation and same key** are used for both directions.

---

### 3. Example

Message: `"H"` → ASCII `72`
Key: `"K"` → ASCII `75`

```
72 ^ 75 = 3
```

So `"H"` becomes an unprintable character.
When XORed again with the same key, we recover `"H"`.

---

## 🎓 Learning Goals

* Understand **symmetric encryption** (same key for encrypt/decrypt).
* See how simple math can hide information.
* Learn why XOR is a foundation of real cryptography.

> ⚠️ **Note**: XOR cipher is not secure in real life because it’s easy to break.
> But it’s a perfect teaching tool.

---

## 📖 Extensions

For curious students, try:

* Adding **Base64 encoding** so ciphertext looks clean and shareable.
* Writing a **GUI version** with Tkinter.
* Extending to support files instead of just short messages.

---

## 🛠 Requirements

* Python 3.6+
* No extra libraries needed

---

## 👩‍🏫 Author’s Note

This project is designed as a **1-hour coding exercise** for intermediate students.
It combines **hands-on programming** with a **gentle introduction to cryptography**.


