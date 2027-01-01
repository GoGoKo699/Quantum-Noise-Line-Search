"""Deterministic check of filters, Gaussian click rates and Hellinger stopping."""
from math import cos, sin, pi, exp, sqrt

def filter_check():
    n = 256
    for j in range(1, 13):
        for l in range(1, 13):
            points = [2*pi*t/n for t in range(n)]
            a = sum(cos(j*x)*cos(l*x) for x in points)/n
            b = sum(sin(j*x)*cos(l*x) for x in points)/n
            assert abs(a - (0.5 if j == l else 0)) < 1e-12 and abs(b) < 1e-12
    step = 0.002
    for theta in (0.001, 0.1, 1):
        # Integrate the Born probability directly over the in-phase field.
        click = sum(step*exp(-x*x/2)*sin(sqrt(theta)*x/2)**2/sqrt(2*pi)
                    for x in (step*i for i in range(-5000, 5001)))
        for q in (0, theta/20, 0.25):
            got = q*(1-click)+(1-q)*click
            expected = q+(1-2*q)*(1-exp(-theta/2))/2
            assert abs(got-expected) < 1e-12
    print("144 filter pairs and 9 Gaussian click rates passed")

def h2(p, q):
    return (sqrt(p)-sqrt(q))**2 + (sqrt(1-p)-sqrt(1-q))**2

def tree(q, cut):
    leaves, weighted = [], []
    def rec(n, clicks, a, b):
        if n == 5 or (cut and b > 4*a):
            leaves.append((sqrt(a)-sqrt(b))**2)
            return
        p = q+(1-2*q)*(0.15 if (clicks+n) % 2 else 0.3)
        weighted.append(sqrt(a*b)*h2(q, p))
        rec(n+1, clicks, a*(1-q), b*(1-p))
        rec(n+1, clicks+1, a*q, b*p)
    rec(0, 0, 1.0, 1.0)
    assert abs(sum(weighted)-sum(leaves)) < 1e-12
    return sum(leaves)

if __name__ == '__main__':
    filter_check()
    for q in (0, 0.01, 0.1, 0.25):
        assert tree(q, False) <= 6*tree(q, True)+1e-12
    print("Adaptive affinity and stopped-law checks passed")
