"""Exact symbolic checks for the six forms and the two local coordinate charts."""

from sympy import Matrix, Rational, diag, eye, expand, factor, sqrt, symbols

z, k, X, t = symbols("z k X t")
s = sqrt(-31)
A = Rational(2639, 4)
Z = z**2
U = 2639*k + 14880*z
c0 = Rational(744, 5)**2
residual = X**2 - (A*Z-31)*k**2 - 3720*z**3*k + c0*Z**2
v = Matrix([k, X, Z*k, z**3, Z*X, Z**2*U])
D = diag(248**2, 248*8*s, 248*2639, 248*14880, 2639*8*s, 2639)
assert 14880 % 248 == 0 and 2639 > 248
assert all(abs(a) < 10**7 for a in D.diagonal())
for sign in (1, -1):
    root = sign*s
    g = 248*k + 8*root*X - Z*U
    assert expand(k*g + 4*((X-root*k)**2 + c0*Z**2) - 4*residual) == 0
    frame = eye(6)
    frame[1, :] = Matrix([[1,sign,-1,-1,0,0]])
    frame[4, :] = Matrix([[0,0,1,0,sign,-1]])
    assert frame.det() == 1
    forms = frame*D*v
    assert expand(forms[1] - 248*g) == expand(forms[4] - 2639*Z*g) == 0
    raw = Matrix([k,g,Z*k,z**3,Z*g,Z**2*U])
    assert expand((raw[1]-248*v[0]+2639*v[2]+14880*v[3])-8*root*v[1]) == 0
    assert expand((raw[4]-248*v[2]+v[5])-8*root*v[4]) == 0
assert (8*s)**2 == -1984
assert 272**88 * 3**7 * 6**6 * 5**7 < 2**755
assert 720*36*139**2*31000*2**14*5**4 < 10**30
assert 4**6*7**2 == 200704
print("Six forms, height constants and determinant bounds passed")


def chart(r):
    return Matrix([[-r*t,1],[-A/(2*r)-r*t**2,t]])


B = chart(s)
assert expand(B.det()-A/(2*s)) == 0
M = (chart(-s)*B.inv()).applyfunc(expand)
h = -4*s**2/A
G = (M.subs(t,0).inv()*M).applyfunc(expand)
assert G == Matrix([[1-h*t**2,h*t],[-2*t+h*t**3,1-h*t**2]])
assert factor(G.det()) == 1
J = (G.diff(t)*G.inv()).applyfunc(expand)
assert J.subs(t,0) == Matrix([[0,h],[-2,0]])
assert J.applyfunc(lambda a:a.coeff(t,2)) == Matrix([[0,h**2],[h,0]])
assert 3*h**2 != 0
print("Local transition and both independent infinitesimal directions passed")
