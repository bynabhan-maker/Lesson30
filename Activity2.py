class computer:
    def __init__(self):
        self.__maxprice = 1600
    def sell(self):
        print("The selling price of the computer is: {} ".format(self.__maxprice))
    def setMaxPrice(self, price):
        self.__maxprice = price

obj = computer()
obj.sell()   

obj.__maxprice = 1100
obj.sell()

obj.setMaxPrice(1100)
obj.sell()