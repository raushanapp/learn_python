# MRO - Method Resolution order
# It determines the order in which base classes are looked up when searching for a method.

class A:
    def process(self):
        print("Process in A")

class B(A):
    def process(self):
        print("Process in B")

class C(A):
    def process(self):
        print("Process in C")

class D(B, C):
    pass

d = D()
d.process()
# print(D.mro())
print(d.process())

class X : pass
class Y:pass
class Z : pass
class A(X,Y):pass
class B(Y,Z):pass
class M(B,A,Z):pass
print(M.mro())