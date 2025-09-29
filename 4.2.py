#Mã hóa thay thế bằng phép toán cộng với k=STT theo danh sách. Plaintext là P=TenCuaBan. Theo Z26
def encode_char(c, k):
    if c.isalpha():  # Kiểm tra nếu ký tự là chữ cái
        base = ord('A') if c.isupper() else ord('a')
        return chr((ord(c) - base + k) % 26 + base)
    return c  # Trả về ký tự không phải chữ cái không thay đổi

def encode_string(s, k):
    return ''.join(encode_char(c, k) for c in s)

# Nhập tên
name = input("Nhập tên của bạn: ")
k = 19
encoded_name = encode_string(name, k)
print("Tên đã mã hóa:", encoded_name)
