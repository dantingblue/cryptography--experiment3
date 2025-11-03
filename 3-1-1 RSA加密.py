import math

p = 1009
q = 3643
n = p * q
phi = (p - 1) * (q - 1)

p1 = p - 1
q1 = q - 1

min_count = float('inf')
e_list = []

for e in range(2, phi):
    if math.gcd(e, phi) != 1:
        continue
    g1 = math.gcd(e - 1, p1)
    g2 = math.gcd(e - 1, q1)
    count = (1 + g1) * (1 + g2)
    if count < min_count:
        min_count = count
        e_list = [e]
    elif count == min_count:
        e_list.append(e)

print(f"最小未加密信息数量: {min_count}")
print(f"满足条件的 e 个数: {len(e_list)}")
print(f"e 的和: {sum(e_list)}")