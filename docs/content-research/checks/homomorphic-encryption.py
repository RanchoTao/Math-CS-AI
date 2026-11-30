"""Check modular correctness and plaintext scale examples.

The tiny parameters and deterministic inputs are only for arithmetic examples.
"""
from fractions import Fraction as Q
from math import gcd,lcm


def check(label, actual, expected):
    assert actual == expected, (label, actual, expected)
    print(f'{label} {actual}')


N = 15
MODULUS = N*N
G = N+1
LAMBDA = lcm(3-1,5-1)


def ell(value):
    assert (value-1)%N == 0
    return (value-1)//N


def encrypt(m,r):
    assert 0<=m<N and 0<r<N and gcd(r,N)==1
    return pow(G,m,MODULUS)*pow(r,N,MODULUS)%MODULUS


def decrypt(c):
    factor = pow(ell(pow(G,LAMBDA,MODULUS)),-1,N)
    return ell(pow(c,LAMBDA,MODULUS))*factor%N


def negacyclic_mul(a,b,t):
    n = len(a)
    out = [0]*n
    for i,x in enumerate(a):
        for j,y in enumerate(b):
            q,r = divmod(i+j,n)
            out[r] += (-1)**q*x*y
    return [c%t for c in out]


def rotate(a,k):
    return a[k:]+a[:k]


def main():
    a,b = encrypt(4,2),encrypt(6,7)
    product = a*b%MODULUS
    check('主例 密文、求值、λ 次幂和明文',
          (a,b,product,pow(product,LAMBDA,MODULUS),decrypt(product)), (173,163,74,151,10))
    check('主例 g^λ、L 与逆元', (pow(G,LAMBDA,MODULUS),ell(pow(G,LAMBDA,MODULUS)),
          pow(ell(pow(G,LAMBDA,MODULUS)),-1,N)), (61,4,4))
    ciphertexts = [encrypt(4,r) for r in (2,7)]
    check('HE-E01 两种密文和解密', (ciphertexts,list(map(decrypt,ciphertexts))), ([173,223],[4,4]))
    a,b = encrypt(9,2),encrypt(11,7)
    product = a*b%MODULUS
    check('HE-E02 模加和与普通整数和', (a,b,product,decrypt(product),9+11), (98,13,149,5,20))
    original = encrypt(3,7)
    weighted = pow(original,4,MODULUS)
    check('HE-E03 公开权重的密文和明文', (original,weighted,decrypt(weighted)), (28,181,12))
    serial, balanced = [1],[1]
    for _ in range(7):
        serial.append(serial[-1]+1)
    while balanced[-1]<8:
        balanced.append(2*balanced[-1])
    check('HE-E04 两种计划深度和最终指数', (len(serial)-1,len(balanced)-1,serial[-1],balanced[-1]), (7,3,8,8))
    check('HE-E05 负循环系数', negacyclic_mul([2,0,0,1],[3,1,0,0],17), [5,2,0,3])
    size = lambda a,b:a+b-1
    check('HE-E06 两段乘法的分量数', (size(2,2),size(size(2,2),2),size(2,2)), (3,4,3))
    delta = 2**20
    near_factor = delta-3
    scale_after = Q(delta**2,near_factor)
    assert Q(1,1_000_000) < scale_after/delta-1 < Q(4,1_000_000)
    check('HE-E07 乘后尺度和除以近似尺度的量纲',
          (delta**2,Q(delta**2,delta),scale_after!=delta), (2**40,2**20,True))
    x,y = Q(3,10),Q(7,10)
    a,b = round(16*x),round(16*y)
    fine = Q(a*b,256)
    rounded = Q(round(Q(a*b,16)),16)
    check('HE-E08 两次缩放下的精确误差',
          (a,b,fine,abs(fine-x*y),rounded,abs(rounded-x*y)), (5,11,Q(55,256),Q(31,6400),Q(3,16),Q(9,400)))
    slots = (2,4,1,7)
    step = tuple(a+b for a,b in zip(slots,rotate(slots,1)))
    final = tuple(a+b for a,b in zip(step,rotate(step,2)))
    check('HE-E09 顺序旋转加和', (step,final), ((6,5,8,9),(14,14,14,14)))
    s = sum([30]*10)
    check('HE-E10 明文整数、模结果与下一个整数界', (s,s%257,s+1), (300,43,301))
    reference = [Q(2,10),Q(-3,10),Q(11,10)]
    decoded = [Q(19,100),Q(-28,100),Q(111,100)]
    differences = [abs(a-b) for a,b in zip(reference,decoded)]
    check('HE-E11 槽误差及验收',
          (differences,max(differences),max(differences)<=Q(15,1000)),
          ([Q(1,100),Q(1,50),Q(1,100)],Q(1,50),False))
    sample = [1,2,3,4]
    total = 1
    for m,r in zip(sample,(2,4,7,8)):
        total = total*encrypt(m,r)%MODULUS
    check('HE-E12 客户端授权解码与独立和', (decrypt(total),sum(sample)), (10,10))


if __name__ == '__main__':
    main()
