# Cho k= STT , và Plaintext = TenCuaBan. Hãy mã hóa theo thuật toán Ceasar. Bằng ngôn ngữ Python
def caesar_cipher(plaintext, k):
    result = ""
    for char in plaintext:
        if char.isalpha():
            shift = k % 26
            new_char = chr(((ord(char) - 65 + shift) % 26) + 65) if char.isupper() else chr(((ord(char) - 97 + shift) % 26) + 97)
            result += new_char
        else:
            result += char
    return result

k = 19
plaintext = "LeKimChi"
ciphertext = caesar_cipher(plaintext, k)
print("Ciphertext:", ciphertext)