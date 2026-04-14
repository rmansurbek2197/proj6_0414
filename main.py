# 26. Sonni binarga o‘girish
n = int(input())
print(bin(n)[2:])

# 27. Ikki son EKUB
import math
a, b = map(int, input().split())
print(math.gcd(a, b))

# 28. EKUK
import math
a, b = map(int, input().split())
print(a*b // math.gcd(a, b))

# 29. Random son
import random
print(random.randint(1, 100))

# 30. Parol tekshirish
pwd = input()
print(len(pwd) >= 8)
