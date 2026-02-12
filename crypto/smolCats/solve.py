#!/usr/bin/env python3
from pwn import *

context.log_level = 'debug'  # See what's happening

io = remote('chall.lac.tf', 31224)

# Receive everything first
data = io.recvuntil(b'*mrrrow?*')
print(data.decode())

# Parse the data
lines = data.decode().split('\n')
n = None
e = None
c = None

for line in lines:
    if 'n = ' in line:
        n = int(line.split('n = ')[1].strip())
    elif 'e = ' in line:
        e = int(line.split('e = ')[1].strip())
    elif 'c = ' in line:
        c = int(line.split('c = ')[1].strip())

print(f"\nn = {n}")
print(f"e = {e}")
print(f"c = {c}")

# Fast factoring
def fast_factor(n):
    if n % 2 == 0:
        return 2, n // 2
    i = 3
    while i * i <= n:
        if n % i == 0:
            return i, n // i
        i += 2
    return None, None

print("\nFactoring...")
p, q = fast_factor(n)
print(f"p = {p}, q = {q}")

phi = (p - 1) * (q - 1)
d = pow(e, -1, phi)
m = pow(c, d, n)

print(f"\nAnswer: {m}")

io.sendline(str(m).encode())
print(io.recvall().decode())