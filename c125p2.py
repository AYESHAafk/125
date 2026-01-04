class abc():
    def __init__(self):
        self.__privvar=900
    def sell(self):
        print("value of private variable: ",self.__privvar)
    def selll(self,price):
        self.__privvar=price
        print("value has changed to ",self.__privvar)

ob=abc()
ob.sell()
__privvar=100
ob.sell()
ob.selll(1000)
ob.sell()


    