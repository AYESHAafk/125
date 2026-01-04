class abc():
    __privvar=76
    def __privmeth(self):
        print("i am private")
    def hello(self):
        print("the value of private variable: ", self.__privvar)

ob=abc()
ob.hello()
print(ob.__privvar)
ob.__privmeth()
