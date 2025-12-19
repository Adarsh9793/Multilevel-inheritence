# MULTILEVEL INHERITENCE

class A:
    def state_1(self):
        print("State 1: In class A")
    def state_2(self):
        print("State 2: In class A")
    def state_3(self):
        print("State 3: In class A")

class B(A):
    def state_4(self):
        print("State 4: In class B")
    def state_5(self):
        print("state 5: In class B")

class C(B):
    def state_6(self):
        print("State 6: In class C")
    def state_7(self):
        print("state 7: In class C")

c = C()
c.state_1()
c.state_2()
c.state_3()
c.state_4()
c.state_5()
c.state_6()
c.state_7()
    