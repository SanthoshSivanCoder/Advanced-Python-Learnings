# MRO - Method Resolution Order
# That conveys the way to find which inherited object will run first and ensures the greater understanding of the priority of each function while inheritance process, for instance multiple inheritance

class A:
    def show(self):
        print("A")

class B(A):
    def show(self):
        print("B")

class C(B,A):
    pass

child_class = C()
child_class.show()


#  C(A, B): # classic conflict in python if you put (A,B)
#  because it follows the first A and B so C -> A -> B
#  but in B, we have inherited property of A, so finally we have to put (B,A)

"""
Always make sure the parent classes don’t contradict each other’s hierarchy.

Python uses C3 linearization algorithm to compute MRO, and it must respect the left-to-right order and parent order consistently.
"""