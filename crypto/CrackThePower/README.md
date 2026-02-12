# Crack the Power

CopperSmith's attack is viable because e is a small composite number.

RSA encrypts message M as $ C \equiv M^e \pmod{N} $. Since e is a small composite number and n very large, we can reasonably assume that $ M^e \pmod{N} = M^e $. Because $ C = M^{20} $, $ M = C^{\frac{1}{20}} $. This functionally solves the problem.