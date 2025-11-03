import random

def egcd(a, b):
    """扩展欧几里得算法"""
    if a == 0:
        return b, 0, 1
    g, x1, y1 = egcd(b % a, a)
    return g, y1 - (b // a) * x1, x1

def invmod(e, et):
    """求模逆元"""
    g, x, _ = egcd(e, et)
    if g != 1:
        raise Exception('No modular inverse')
    return x % et

def rsa_keygen(p, q, e=65537):
    """RSA密钥生成"""
    n = p * q
    et = (p - 1) * (q - 1)
    
    # 检查e与et是否互质，如果不互质则自动选择合适的e值
    g, _, _ = egcd(e, et)
    if g != 1:
        # 尝试常用的e值
        for new_e in [3, 5, 17, 65537]:
            g, _, _ = egcd(new_e, et)
            if g == 1:
                e = new_e
                break
        else:
            raise Exception(f'无法找到与 et 互质的 e 值')
    
    d = invmod(e, et)
    return (e, n), (d, n), et

def rsa_encrypt(m, pub_key):
    """RSA加密"""
    e, n = pub_key
    return pow(m, e, n)

def rsa_decrypt(c, priv_key):
    """RSA解密"""
    d, n = priv_key
    return pow(c, d, n)

def string_to_number(s):
    """字符串转数字"""
    hex_str = s.encode('utf-8').hex()
    return int(hex_str, 16)

def number_to_string(n):
    """数字转字符串"""
    hex_str = hex(n)[2:]
    # 处理奇数长度的情况
    if len(hex_str) % 2:
        hex_str = '0' + hex_str
    return bytes.fromhex(hex_str).decode('utf-8')

print("=== RSA密钥生成与测试 ===\n")

# 测试1: 使用小素数
print("=== 测试1: 小素数 ===")
p1, q1 = 61, 53
print(f"p = {p1}, q = {q1}")
pub1, priv1, et1 = rsa_keygen(p1, q1, e=3)
n1 = p1 * q1
d1 = priv1[0]
print(f"n = p * q = {n1}")
print(f"et = (p-1)*(q-1) = {et1}")
print(f"e = {pub1[0]}")
print(f"d = invmod(e, et) = {d1}")
print(f"公钥: [e, n] = [{pub1[0]}, {pub1[1]}]")
print(f"私钥: [d, n] = [{priv1[0]}, {priv1[1]}]")

m1 = 42
c1 = rsa_encrypt(m1, pub1)
m1_dec = rsa_decrypt(c1, priv1)
print(f"\n加密测试:")
print(f"明文 m = {m1}")
print(f"密文 c = m^e mod n = {c1}")
print(f"解密 m = c^d mod n = {m1_dec}")
print(f"测试结果: {'成功' if m1 == m1_dec else '失败'}")

# 测试2: 使用大素数
print("\n=== 测试2: 大素数 ===")
p2, q2 = 1000003, 2000003
print(f"p = {p2}, q = {q2}")
pub2, priv2, et2 = rsa_keygen(p2, q2)
n2 = p2 * q2
d2 = priv2[0]
print(f"n = p * q = {n2}")
print(f"et = (p-1)*(q-1) = {et2}")
print(f"e = {pub2[0]}")
print(f"d = invmod(e, et) = {d2}")
print(f"公钥: [e, n] = [{pub2[0]}, {pub2[1]}]")
print(f"私钥: [d, n] = [{priv2[0]}, {priv2[1]}]")

m2 = 123456
c2 = rsa_encrypt(m2, pub2)
m2_dec = rsa_decrypt(c2, priv2)
print(f"\n加密测试:")
print(f"明文 m = {m2}")
print(f"密文 c = m^e mod n = {c2}")
print(f"解密 m = c^d mod n = {m2_dec}")
print(f"测试结果: {'成功' if m2 == m2_dec else '失败'}")

# 测试3: 字符串加密
print("\n=== 测试3: 字符串加密 ===")
p3, q3 = 101, 103
print(f"p = {p3}, q = {q3}")
pub3, priv3, et3 = rsa_keygen(p3, q3)
n3 = p3 * q3
d3 = priv3[0]
print(f"n = p * q = {n3}")
print(f"et = (p-1)*(q-1) = {et3}")
print(f"e = {pub3[0]}")
print(f"d = invmod(e, et) = {d3}")
print(f"公钥: [e, n] = [{pub3[0]}, {pub3[1]}]")
print(f"私钥: [d, n] = [{priv3[0]}, {priv3[1]}]")

text = "Hello RSA!"
print(f"\n原始字符串: {text}")

# 字符串转数字
m_text = string_to_number(text)
print(f"字符串转数字: {m_text}")

# 加密
c_text = rsa_encrypt(m_text, pub3)
print(f"加密后密文: {c_text}")

# 解密
m_text_dec = rsa_decrypt(c_text, priv3)
print(f"解密后数字: {m_text_dec}")

# 数字转字符串
text_dec = number_to_string(m_text_dec)
print(f"解密字符串: {text_dec}")
print(f"测试结果: {'成功' if text == text_dec else '失败'}")