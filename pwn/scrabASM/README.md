# Scrab ASM

"Vulnerability": allows you to execute shellcode

Solution:
- srand(time(NULL))
- seed would be the time at connection and account for mild offset
- with seed can determine how many iterations it would take to be at a certain "hand"
- running execve("/bin/sh") would take 22 bytes
- stager shellcode runs read(0,0x1337000e,0x1000) to make the server read more bits
- supply shellcode to run execve("/bin/sh")
- shell access acquired
```
$ ls
flag.txt run

$ cat flag.txt
lactf{gg_y0u_sp3ll3d_sh3llc0d3}
```